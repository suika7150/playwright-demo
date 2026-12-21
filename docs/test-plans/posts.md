# Posts API 測試計畫

## 測試目標

驗證 Posts API 的 HTTP 狀態碼與回應資料是否符合預期。

## 測試範圍

- GET 查詢文章
- POST 新增文章
- PUT 更新文章
- DELETE 刪除文章
- 查詢不存在的文章

## 測試環境

- API 服務：JSONPlaceholder
- 自動化工具：Playwright、pytest

## 測試方式

- 驗證 HTTP 狀態碼。
- 驗證回應欄位與資料型別。
- 使用 pytest 參數化測試不存在的文章 ID。

## 已知限制

JSONPlaceholder 不會真正保存新增、更新與刪除的資料。
因此無法驗證資料持久化。

## 通過條件

所有測試案例的實際結果均符合預期。
