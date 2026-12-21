# 專案測試規範

- API 測試放在 tests/api/。
- UI 測試放在 tests/ui/。
- 使用 pytest 命名測試函式。
- 測試必須包含明確的 assert 或 Playwright expect。
- 共用 fixture 放在 tests/conftest.py。
- 不得將 API key、Token 或密碼寫入程式碼。
- 新增測試時，說明測試目的與預期結果。