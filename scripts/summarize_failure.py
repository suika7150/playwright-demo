import os
import xml.etree.ElementTree as ET
from pathlib import Path
from gemini_client import generate_text

# 取得專案根目錄
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# 定義 API 與 UI 測試報告路徑
REPORTS = [
    PROJECT_ROOT / "reports" / "api-junit.xml",
    PROJECT_ROOT / "reports" / "ui-junit.xml",
]
# 定義 Issue 內容輸出路徑
OUTPUT = PROJECT_ROOT / "reports" / "issue_body.md"

# 限制送給 AI 的失敗資訊長度
MAX_CHARS = 3000

def collect_failures(path):
    # 如果報告不存在，回傳空清單
    if not os.path.exists(path):
        return []
    
    # 解析 JUnit XML 報告
    root = ET.parse(path).getroot()
    failures = []

    # 逐一檢查測試案例
    for case in root.iter("testcase"):
        # 看這個測試底下有沒有 failure 或 error
        for tag in ("failure", "error"):
            node = case.find(tag)
            if node is not None:
                name = f"{case.get('classname')}::{case.get('name')}"
                message = " ".join((node.get("message") or "").split())[:300]
                failures.append(f"- {name}：{message}")
    return failures

def ask_gemini(failure_text: str) -> str:
    # 定義 AI 摘要需求
    prompt = (
        "以下是 CI 自動化測試失敗的資訊。"
        "請用繁體中文，用 3 到 5 句話說明："
        "哪些測試失敗、可能的原因、建議先檢查什麼。"
        "只根據提供的內容，不要編造。\n\n"
        + failure_text
    )
    # 呼叫共用 Gemini 元件
    return generate_text(prompt)

def main():
    # 收集 API 與 UI 報告中的失敗案例
    failures = []

    for report in REPORTS:
        failures.extend(collect_failures(report))

    # 限制送給 Gemini 的內容長度
    failure_text = "\n".join(failures)[:MAX_CHARS]

    # 加入 GitLab Pipeline 資訊
    lines = [
        f"- pipeline：{os.getenv('CI_PIPELINE_URL', '')}",
        f"- commit：{os.getenv('CI_COMMIT_SHORT_SHA', '')}",
        "",
    ]

    # 記錄未產生的測試報告
    for report in REPORTS:
        if not report.exists():
            lines.append(
                f"- 缺少報告：{report.name}，請查看 Pipeline 日誌。"
            )

    lines.append("")

    if failures:
        lines += ["## 失敗的測試", failure_text, ""]

        # AI 摘要失敗時，仍保留原始失敗資訊供後續開單
        try:
            lines += ["## AI 摘要（僅供參考）", ask_gemini(failure_text), ""]
        except Exception as e:
            print(f"AI 摘要失敗，略過。錯誤類型：{type(e).__name__}")
    else:
        lines += ["找不到測試報告或失敗案例，請直接查看 pipeline。"]

    # 確保報告資料夾存在
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)

    # 儲存 GitHub Issue 內容
    OUTPUT.write_text("\n".join(lines), encoding="utf-8")

    print(f"Issue 內容已儲存至 {OUTPUT}")


if __name__ == "__main__":
    main() 