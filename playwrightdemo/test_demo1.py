
from playwright.sync_api import Page, expect


def test_framehandling(page:Page):
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    iframe=page.frame_locator("#courses-iframe")
    iframe.get_by_role("link", name="All Access plan").click()
    expect(iframe.get_by_text("Happy Subscibers!")).to_be_visible()