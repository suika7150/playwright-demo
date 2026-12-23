from pathlib import Path
import pypandoc
from gemini_client import generate_text

# 取得專案根目錄
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# 定義需求文件路徑
REQUIREMENTS_FILE = (
    PROJECT_ROOT / "docs" / "requirements" / "posts-requirements.md"
)

OUTPUT_FILE = (
    PROJECT_ROOT / "docs" / "test-plans" / "posts-test-plan.md"
)

def main():
    # 讀取需求
    requirements = REQUIREMENTS_FILE.read_text(encoding="utf-8")

    # 告訴 Gemini 如何撰寫測試計畫
    prompt = f"""
你是一位 API 測試工程師。

請根據以下需求，以繁體中文產生 Markdown 測試計畫。

計畫須包含
- 測試目標
- 測試範圍
- 測試環境
- 正向與反向測試情境
- 通過條件
- 已知限制

請勿加入需求未定義的預期結果。
只輸出 Markdown 內容。

需求文件
{requirements}
"""

    # 呼叫共用 Gemini 模組
    test_plan = generate_text(prompt)

    # 儲存測試計畫
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(test_plan, encoding="utf-8")
    print(f"Markdown 測試計畫已儲存至 {OUTPUT_FILE}")
    
    # 將 Markdown 測試計畫轉成 Word
    word_file = OUTPUT_FILE.with_suffix(".docx")
    pypandoc.convert_file(
        str(OUTPUT_FILE),
        "docx",
        outputfile=str(word_file),
    )
    print(f"Word 測試計畫已儲存至 {word_file}")

if __name__ == "__main__":
    main()