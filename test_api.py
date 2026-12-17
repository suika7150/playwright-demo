import os
import pytest
from dotenv import load_dotenv
from playwright.sync_api import sync_playwright

load_dotenv() # 載入 .env 檔案中的環境變數
API_BASE_URL = os.getenv("API_BASE_URL")

if not API_BASE_URL:
    raise ValueError("找不到 API_BASE_URL，請檢查 .env 或 GitLab CI Variables 設定")

@pytest.fixture(scope="module")
def api_context():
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

# GET 請求（查詢資料）
def test_get(api_context):
        res = api_context.get("/posts/2")
        data_get = res.json()
        assert res.status == 200
        assert data_get["id"] == 2
        assert isinstance(data_get["title"], str)
        assert isinstance(data_get["body"], str)
        assert isinstance(data_get["userId"], int)
        print("GET 查詢成功，回傳內容：", data_get)

# POST 請求（新增資料）
def test_post(api_context):
        new_post = {
            "title": "Playwright API 自動化測試",
            "body": "CRUD 測試內容",
            "userId": 10
        }
        res_post = api_context.post("/posts", data=new_post)
        # 新增資源成功，標準 HTTP 狀態碼通常為 201 (Created)
        assert res_post.status == 201
        data_post = res_post.json()
        assert data_post["title"] == new_post["title"]
        assert data_post["userId"] == 10
        assert "id" in data_post  # 確認伺服器有產生新 ID
        print("POST 新增成功，回傳內容：", data_post)

# PUT 請求（完整更新資料）
def test_updated(api_context):
        updated_post = {
            "id": 1,
            "title": "更新後的標題",
            "body": "這是透過 PUT 修改的內容",
            "userId": 1
        }
        res_put = api_context.put("/posts/1", data=updated_post)
        assert res_put.status == 200
        data_put = res_put.json()
        assert data_put["title"] == "更新後的標題"
        print("PUT 修改成功，回傳內容：", data_put)

# DELETE 請求（刪除資料）
def test_delete(api_context):
        res_delete = api_context.delete("/posts/1")
        # 刪除成功通常回傳 200 (OK) 或 204 (No Content)
        assert res_delete.status in [200, 204]
        print("DELETE 刪除成功，狀態碼：", res_delete.status)

# 反向測試：查詢不存在的文章，確認 API 正確回傳 404
@pytest.mark.negative # 標記這個測試為負向測試
@pytest.mark.parametrize("post_id", [0, 9999, 10000])
def test_get_missing(api_context, post_id):
        # 預期使用一個不存在的文章 ID 發送 GET 請求
        response = api_context.get(f"/posts/{post_id}")
        # 預期找不到文章回應404
        assert response.status == 404