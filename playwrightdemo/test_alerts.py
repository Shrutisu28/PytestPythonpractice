from playwright.sync_api import Page

def handler(dialog):
    dialog.accept()

def test_alerts(page:Page):
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    page.on("dialog", handler)
    page.get_by_role("button", name="Confirm").click()
