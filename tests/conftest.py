import os
import pytest
from dotenv import load_dotenv
from playwright.sync_api import sync_playwright






@pytest.fixture(scope="module")
def api_context():
    load_dotenv() # 載入 .env 檔案中的環境變數
    API_BASE_URL = os.getenv("API_BASE_URL")
    if not API_BASE_URL:
        raise ValueError(
            "找不到 API_BASE_URL，請檢查 .env 或 GitLab CI Variables 設定"
        )
    
    print("=== 開始執行 API 測試 ===")
    with sync_playwright() as p:
        # 建立 API 請求上下文
        request_context = p.request.new_context(
            base_url=API_BASE_URL
        )
        # yield 會把建立好的連線交給下面的測試函式使用
        yield request_context
        # 當所有測試都跑完後，程式會自動回到這裡執行清理動作（取代 try...finally）
        request_context.dispose()