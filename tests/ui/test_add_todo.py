import pytest
from playwright.sync_api import Page, expect

@pytest.mark.ui
def test_add_todo(page: Page) -> None:
    # 開啟 TodoMVC 網頁
    page.goto("https://demo.playwright.dev/todomvc/")

    # 輸入待辦事項
    todo_input = page.get_by_role(
        "textbox", name="What needs to be done?"
    )
    todo_input.fill("學習 Playwright")

    # 按 Enter 新增待辦
    todo_input.press("Enter")

    # 驗證待辦事項已出現在畫面上
    expect(page.get_by_test_id("todo-title")).to_have_text(
        "學習 Playwright"
    )