from playwright.sync_api import Page


def test_mouse_hover(page: Page):
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    mouse_button=page.get_by_role("button", name="Mouse")
    mouse_button.hover()
    top_value=page.get_by_role("link", name="Top")
    print(top_value.text_content())
    top_value.click()


