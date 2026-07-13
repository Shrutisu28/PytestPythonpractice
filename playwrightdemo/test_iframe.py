from playwright.sync_api import Page, expect


def test_iframe(page:Page):
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    frame=page.frame_locator("#courses-iframe")
    frame.get_by_role("link", name="Courses", exact=True).click()
    expect(frame.get_by_text("All-Access Membership")).to_be_visible()

