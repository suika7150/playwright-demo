from playwright.sync_api import sync_playwright

def test_api_demo():
    with sync_playwright() as p:
        # 建立 API 請求上下文
        request_context = p.request.new_context(
            base_url="https://jsonplaceholder.typicode.com"
        )

        try:
            # GET 請求（查詢資料）
            res_get = request_context.get("/posts/1")
            # 驗證 HTTP 狀態碼是否為 200
            assert res_get.ok
            assert res_get.status == 200
            print("GET 查詢成功，回傳資料 : ", res_get.json())

            # POST 請求（新增資料）
            new_post = {
                "title": "Playwright API 自動化測試",
                "body": "CRUD 測試內容",
                "userId": 10
            }

            res_post = request_context.post("/posts", data=new_post)
            # 新增資源成功，標準 HTTP 狀態碼通常為 201 (Created)
            assert res_post.status == 201
            data_post = res_post.json()
            assert data_post["title"] == new_post["title"]
            assert data_post["userId"] == 10
            assert "id" in data_post  # 確認伺服器有產生新 ID
            print("POST 新增成功，回傳內容：", data_post)

            # PUT 請求（完整更新資料）
            updated_post = {
                "id": 1,
                "title": "更新後的標題",
                "body": "這是透過 PUT 修改的內容",
                "userId": 1
            }
            res_put = request_context.put("/posts/1", data=updated_post)
            
            assert res_put.status == 200
            data_put = res_put.json()
            assert data_put["title"] == "更新後的標題"
            print("PUT 修改成功，回傳內容：", data_put)

            # DELETE 請求（刪除資料）
            res_delete = request_context.delete("/posts/1")
            
            # 刪除成功通常回傳 200 (OK) 或 204 (No Content)
            assert res_delete.status in [200, 204]
            print("DELETE 刪除成功，狀態碼：", res_delete.status)
            
        finally:
            # 關閉請求上下文
            request_context.dispose()