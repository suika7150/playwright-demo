import os
from dotenv import load_dotenv
from google import genai

# 載入本機環境設定
load_dotenv()

# 預設使用的 Gemini 模型
DEFAULT_MODEL = "gemini-3.5-flash-lite"

def generate_text(prompt: str) -> str:
     # 取得 Gemini API 金鑰
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise RuntimeError("請設定 GEMINI_API_KEY")

    # 呼叫 Gemini 產生文字
    with genai.Client(api_key=api_key) as client:
        response = client.models.generate_content(
            model=DEFAULT_MODEL,
            contents=prompt,
        )

    if not response.text or not response.text.strip():
        raise RuntimeError("Gemini 沒有回傳文字")

    return response.text