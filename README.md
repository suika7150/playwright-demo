# Playwright API 與 UI 測試練習

本專案用於練習 Playwright、pytest、GitLab CI 與 Gemini AI 整合，
包含 API 測試、UI 測試、JUnit 報告與 CI 失敗自動開單流程。

## 使用工具

- Python 3.12+
- Playwright：執行 API 與瀏覽器測試
- pytest：管理測試案例、fixture 與測試標記
- pytest-playwright：提供 UI 測試使用的 `page` fixture
- uv：管理依賴與鎖定套件版本
- python-dotenv：載入本機 `.env` 設定
- GitLab CI：自動執行測試與產生報告
- GitHub Issues：追蹤 CI 測試失敗
- Gemini AI：產生測試計畫草稿與失敗摘要
- Google Gen AI SDK：呼叫 Gemini API
- pypandoc-binary：將 Markdown 轉換為 Word

## 專案結構

- `tests/api/` 保存 API 測試。
- `tests/ui/` 保存 UI 錄製腳本。
- `tests/conftest.py` 提供共用 fixture。
- `scripts/` 保存 Gemini 整合、測試計畫產生與 GitHub 開單程式。
- `docs/requirements/` 保存功能需求文件。
- `docs/test-plans/` 保存測試計畫。
- `docs/test-cases/` 保存測試案例文件。
- `reports/` 保存執行測試與產生 Issue 時的報告。
- `AGENTS.md` 記錄 AI Agent 的專案規範。

## 安裝與環境設定

### 安裝 uv

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

確認 uv 已安裝版本

```powershell
uv --version
```

### 安裝依賴

在專案根目錄執行

```powershell
uv sync --locked --dev
```

### 安裝 Chromium

```powershell
uv run playwright install chromium
```

### 本機環境變數

在專案根目錄建立 `.env`。

```dotenv
API_BASE_URL=https://jsonplaceholder.typicode.com
GEMINI_API_KEY
GITHUB_TOKEN
GITHUB_REPO
```

## API 測試

目前使用 JSONPlaceholder 練習 posts API。

| 測試項目 | 驗證內容                       |
| -------- | ------------------------------ |
| GET      | 查詢文章與回應欄位             |
| POST     | 新增文章與回應內容             |
| PUT      | 更新文章與回應內容             |
| DELETE   | 刪除文章與狀態碼               |
| Negative | 查詢不存在的文章，預期回傳 404 |

> JSONPlaceholder 會模擬 POST、PUT、DELETE 的回應，
> 資料不會真正持久保存。

### 執行 API 測試

```powershell
uv run pytest -m "not ui" -sv
```

### 只執行反向測試

```powershell
uv run pytest -m negative -sv
```

## UI 測試

目前使用 [Playwright TodoMVC](https://demo.playwright.dev/todomvc/)
練習瀏覽器操作。

已完成的測試

- 新增待辦事項並驗證顯示文字。

### 執行 UI 測試

```powershell
uv run pytest -m ui
```

### 顯示瀏覽器操作

```powershell
uv run pytest -m ui --headed --slowmo 1000 -sv
```

## pytest 測試指令

### 執行全部測試

```powershell
uv run pytest -sv
```

### 查看測試案例

```powershell
uv run pytest --collect-only -q
```

### 測試參數說明

| 參數            | 用途                    |
| --------------- | ----------------------- |
| `-s`            | 顯示測試中的 print 輸出 |
| `-v`            | 顯示各測試案例名稱      |
| `-m ui`         | 只執行 UI 測試          |
| `-m negative`   | 只執行反向測試          |
| `--headed`      | 顯示瀏覽器              |
| `--slowmo 1000` | 放慢瀏覽器操作          |

## JUnit 測試報告

`pyproject.toml` 已設定 pytest 自動產生 JUnit XML 報告。

執行全部測試時，報告會儲存至 `reports/junit.xml`。

### 分別產生 API 與 UI 報告

```powershell
uv run pytest -m "not ui" --junitxml=reports/api-junit.xml
uv run pytest -m ui --junitxml=reports/ui-junit.xml
```

產生的報告

```text
reports/
├── api-junit.xml
└── ui-junit.xml
```

## GitLab CI 流程

GitLab CI 包含 `test` 與 `report` 兩個階段。

```text
GitLab Pipeline
       │
       ▼
   test 階段
       │
       ├── api-test
       │      └── api-junit.xml
       │
       └── ui-test
              └── ui-junit.xml
       │
       ▼
   report 階段
       │
       ├── 測試成功
       │      └── Pipeline 通過
       │
       └── 測試失敗
              │
              ├── 非預設分支
              │      └── 跳過開單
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

### CI Jobs

| Job                       | 用途                  | 輸出                    |
| ------------------------- | --------------------- | ----------------------- |
| `api-test`                | 執行 API 測試         | `reports/api-junit.xml` |
| `ui-test`                 | 執行 Chromium UI 測試 | `reports/ui-junit.xml`  |
| `create-issue-on-failure` | 彙整失敗資訊並開單    | `reports/issue_body.md` |

### 失敗處理

- Gemini 摘要成功時，Issue 會包含 AI 摘要。
- Gemini 摘要失敗時，仍會使用測試失敗資訊嘗試建立 Issue。
- 若測試報告不存在，Issue 會提示查看 Pipeline 日誌。
- 自動開單僅在預設分支的 Pipeline 失敗時執行。

### GitLab CI/CD Variables

在 GitLab 專案的 Settings → CI/CD → Variables 設定

| 變數             | 用途                                         |
| ---------------- | -------------------------------------------- |
| `API_BASE_URL`   | API 測試網址                                 |
| `GEMINI_API_KEY` | 呼叫 Gemini API                              |
| `GITHUB_TOKEN`   | 授權建立 GitHub Issue                        |
| `GITHUB_REPO`    | GitHub repository，格式為 `owner/repository` |

## Gemini 測試計畫

本專案可讀取需求文件，透過 Gemini 產生測試計畫草稿，
並儲存為 Markdown 與 Word 格式。

執行前請設定 `GEMINI_API_KEY`。

```powershell
uv run python .\scripts\generate_test_plan.py
```

### 輸入文件

- `docs/requirements/posts-requirements.md`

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

## 自動化腳本

| 檔案                    | 用途                                    |
| ----------------------- | --------------------------------------- |
| `gemini_client.py`      | 共用 Gemini API 呼叫功能                |
| `generate_test_plan.py` | 根據需求產生測試計畫                    |
| `summarize_failure.py`  | 解析 API 與 UI JUnit 報告並產生失敗摘要 |
| `create_issue.py`       | 建立 GitHub Issue                       |
