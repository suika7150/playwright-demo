import os
import xml.etree.ElementTree as ET
from dotenv import load_dotenv
from google import genai

load_dotenv()

REPORT = "reports/junit.xml"
OUTPUT = "reports/issue_body.md"
MAX_CHARS = 3000 # 送給 AI 的內容上限

def collect_failures(path):
    if not os.path.exists(path): # 如果 report.xml 不存在，就回傳空清單
        return []
    root = ET.parse(path).getroot()
    failures = []
    for case in root.iter("testcase"):
        for tag in ("failure", "error"): # 看這個測試底下有沒有 failure 或 error
            node = case.find(tag)
            if node is not None:
                name = f"{case.get('classname')}::{case.get('name')}"
                message = " ".join((node.get("message") or "").split())[:300]
                failures.append(f"- {name}：{message}")
    return failures

def ask_gemini(failure_text):

    client = genai.Client()  # 讀環境變數 GEMINI_API_KEY
    prompt = (
        "以下是 CI 自動化測試失敗的資訊。請用繁體中文，用 3 到 5 句話說明："
        "哪些測試失敗、可能的原因、建議先檢查什麼。只根據提供的內容，不要編造。\n\n"
        + failure_text
    )
    resp = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
    )
    return resp.text


def main():
    failures = collect_failures(REPORT)
    failure_text = "\n".join(failures)[:MAX_CHARS]

    lines = [
        f"- pipeline：{os.getenv('CI_PIPELINE_URL', '')}",
        f"- commit：{os.getenv('CI_COMMIT_SHORT_SHA', '')}",
        "",
    ]

    if failures:
        lines += ["## 失敗的測試", failure_text, ""]
        try:
            lines += ["## AI 摘要（僅供參考）", ask_gemini(failure_text), ""]
        except Exception as e:
            print(f"AI 摘要失敗，略過：{e}")
    else:
        lines += ["找不到測試報告或失敗案例，請直接查看 pipeline。"]

    with open(OUTPUT, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))


if __name__ == "__main__":
    main() 