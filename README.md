# Playwright API 測試練習

本專案用於練習 Playwright、pytest、GitLab CI 與 Gemini AI 整合。

## 專案結構說明

- `tests/api/` 保存 API 測試。
- `tests/ui/` 保存 UI 錄製腳本。
- `tests/conftest.py` 提供共用 fixture。
- `scripts/` 保存 Gemini 整合、測試計畫產生與 GitHub 開單程式。
- `docs/requirements/` 保存功能需求文件。
- `docs/test-plans/` 保存測試計畫。
- `docs/test-cases/` 保存測試案例文件。
- `reports/` 保存執行測試與產生 Issue 時的報告。
- `AGENTS.md` 記錄 AI Agent 的專案規範。

## 自動化腳本

| 檔案                    | 用途                          |
| ----------------------- | ----------------------------- |
| `gemini_client.py`      | 共用 Gemini API 呼叫功能      |
| `generate_test_plan.py` | 根據需求產生測試計畫          |
| `summarize_failure.py`  | 解析 JUnit 報告並產生失敗摘要 |
| `create_issue.py`       | 建立 GitHub Issue             |

## 使用工具

- Python 3.12+
- Playwright：透過 `APIRequestContext` 發送 API 請求
- pytest：執行測試、管理 fixture 與參數化測試
- uv：管理依賴與鎖定套件版本
- python-dotenv：在本機載入 `.env` 設定
- GitLab CI：自動執行測試並產生 JUnit 報告
- GitHub Issues：追蹤 CI 測試失敗
- Gemini AI：產生測試計畫草稿與 CI 測試失敗摘要
- Google Gen AI SDK：呼叫 Gemini API
- pypandoc-binary：將 Markdown 測試計畫轉換為 Word

## 測試內容

目前使用 JSONPlaceholder 練習 posts API，包含：

- GET：查詢文章及驗證回應欄位
- POST：新增文章請求與回應檢查
- PUT：更新文章請求與回應檢查
- DELETE：刪除文章請求與狀態碼檢查
- 反向測試：查詢不存在的文章 ID，預期回應 404

> JSONPlaceholder 適合練習 API 請求與回應，但 POST、PUT、DELETE 的變更不會真正持久保存，因此這裡不是完整的資料持久化 CRUD 驗證。

## 安裝

在專案根目錄執行

```powershell
uv sync --locked --dev
```

## 本機環境設定

在專案根目錄建立 `.env`，加入

```dotenv
API_BASE_URL=https://jsonplaceholder.typicode.com
GEMINI_API_KEY
GITHUB_TOKEN
GITHUB_REPO
```

## 執行全部測試

```powershell
uv run pytest -sv
```

## 只執行反向測試

```powershell
uv run pytest -sv -m negative
```

`-s` 會顯示測試中的 `print` 輸出，`-v` 會列出各個測試案例。你目前的程式有 `print`，所以用 `-sv` 看得到那些訊息。

只查看 pytest 收集到的測試

```powershell
uv run pytest --collect-only -q
```

產生本機 JUnit 報告

```powershell
uv run pytest --junitxml=reports/junit.xml
```

也可使用 pytest 已設定自動產生 JUnit XML 報告。

```powershell
uv run pytest
```

## GitLab CI 流程

GitLab CI 包含 `test` 與 `report` 兩個階段。

```text
本機 Git Push
      │
      ├── GitHub
      │
      └── GitLab
      │
      ▼
執行 API 自動化測試
      │
      ▼
產生 JUnit 測試報告
      │
      ├── 測試成功
      │      └── Pipeline 通過
      │
      └── 測試失敗
             │
             ├── 非預設分支
             │      └── 跳過自動開單
             │
             └── 預設分支 (main)
                    │
                    ▼
              讀取失敗報告
                    │
                    ▼
              Gemini AI 摘要
                    │
                    ▼
              建立 GitHub Issue
```

### 失敗處理

- Gemini 摘要成功時，Issue 會包含 AI 摘要。
- Gemini 摘要失敗時，程式仍會使用測試失敗資訊嘗試建立 Issue。
- 若測試報告不存在，Issue 會提示查看 Pipeline 日誌。
- 自動開單僅在預設分支的 Pipeline 失敗時執行。

## GitLab CI/CD Variables

在 GitLab 專案的 Settings → CI/CD → Variables 設定以下變數。

| 變數             | 用途                                         |
| ---------------- | -------------------------------------------- |
| `API_BASE_URL`   | API 測試網址                                 |
| `GEMINI_API_KEY` | 呼叫 Gemini API                              |
| `GITHUB_TOKEN`   | 授權建立 GitHub Issue                        |
| `GITHUB_REPO`    | GitHub repository，格式為 `owner/repository` |

API 金鑰與 Token 應使用 GitLab 的遮罩變數，請勿寫入程式碼。

## UI 測試

## Gemini 測試計畫產生

本專案可讀取需求文件，透過 Gemini 產生測試計畫草稿，
並儲存為 Markdown 與 Word 格式。

執行前請設定 `GEMINI_API_KEY`。

```powershell
uv run python .\scripts\generate_test_plan.py
```

### 輸入文件

`docs/requirements/posts-requirements.md`

### 輸出文件

- `docs/test-plans/posts-test-plan.md`
- `docs/test-plans/posts-test-plan.docx`

### 產生流程

```text
需求文件
    │
    ▼
Gemini 產生測試計畫
    │
    ▼
儲存 Markdown
    │
    ▼
轉換 Word
    │
    ▼
人工審查
```
