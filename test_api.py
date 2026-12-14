from playwright.sync_api import sync_playwright

def test_api_demo():
    with sync_playwright() as p:
        # 建立 API 請求上下文
        request_context = p.request.new_context(
            base_url="https://jsonplaceholder.typicode.com"
        )

        # GET 請求（查詢資料）
        response_get = request_context.get("/posts/1")

        # 驗證 HTTP 狀態碼是否為 200
        assert response_get.ok # 等同於 status 在 200~299 之間
        assert response_get.status == 200
        print("測試成功，回傳資料 : ", response_get.json())

        request_context.dispose()  # 關閉 API 請求上下文