import pytest
from playwright.sync_api import Page, expect

@pytest.mark.ui
def test_complete_todo (page: Page) -> None:
    # 開啟 TodoMVC
    page.goto("https://demo.playwright.dev/todomvc/")

    # 新增待辦
    todo_input = page.get_by_role(
        "textbox", name="What needs to be done?"
    )
    todo_input.fill("學習 Playwright")
    todo_input.press("Enter")

    # 標記完成
    checkbox = page.get_by_role("checkbox", name="Toggle Todo")
    checkbox.check()

    expect(checkbox).to_be_checked()
