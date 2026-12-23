# Posts API 需求

## 查詢文章

- GET /posts/{id} 可查詢文章。
- 查詢成功時回傳 HTTP 200。
- 回應須包含以下欄位
  - id 為整數。
  - title 為字串。
  - body 為字串。
  - userId 為整數。

## 新增文章

- POST /posts 接收 title、body、userId。
- 成功時回傳 HTTP 201。
- 回應包含新增資料與 id。

## 更新文章

- PUT /posts/{id} 接收更新後的文章資料。
- 成功時回傳 HTTP 200。
- 回應中的 title 符合送出的資料。

## 刪除文章

- DELETE /posts/{id} 用於刪除文章。
- 成功時預期回傳 HTTP 200 或 204。

## 反向情境

- 查詢不存在的文章 ID 時，回傳 HTTP 404。

## 限制

JSONPlaceholder 會模擬新增、更新與刪除的回應。
資料不會真正持久保存。
