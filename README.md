# Playwright API 測試練習

這是用來練習 pytest、Playwright API 測試與 GitLab CI 的專案。

## 使用工具

- Python 3.12+
- Playwright：透過 `APIRequestContext` 發送 API 請求
- pytest：執行測試、管理 fixture、參數化測試與測試標記
- python-dotenv：在本機載入 `.env` 設定
- GitLab CI：自動執行測試並產生 JUnit 報告

## 測試內容

目前使用 JSONPlaceholder 練習 posts API，包含：

- GET：查詢文章及驗證回應欄位
- POST：新增文章請求與回應檢查
- PUT：更新文章請求與回應檢查
- DELETE：刪除文章請求與狀態碼檢查
- 反向測試：查詢不存在的文章 ID，預期回應 404

> JSONPlaceholder 適合練習 API 請求與回應，但 POST、PUT、DELETE 的變更不會真正持久保存，因此這裡不是完整的資料持久化 CRUD 驗證。

## 安裝

uv sync --dev

## 環境設定

API_BASE_URL

## 執行全部測試

pytest -sv

## 只執行反向測試

pytest -sv -m negative

`-s` 會顯示測試中的 `print` 輸出，`-v` 會列出各個測試案例。你目前的程式有 `print`，所以用 `-sv` 看得到那些訊息。
