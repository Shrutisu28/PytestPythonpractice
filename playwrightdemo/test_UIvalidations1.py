import time

from playwright.sync_api import Page, expect


def test_UIvalidations1(page:Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_role("textbox", name="Username:").fill("rahulshettyacademy")
    page.get_by_label("Password:").fill("Learning@830$3mK2")
    page.locator("#terms").check()
    page.get_by_role("button", name="Sign In").click()
    p1=page.locator("app-card").filter(has_text="iphone X")
    p1.get_by_role("button", name="Add").click()
    p2 = page.locator("app-card").filter(has_text="Nokia Edge")
    p2.get_by_role("button", name="Add").click()
    page.get_by_text("Checkout").click()
    expect(page.locator(".media-body")).to_have_count(2)
   ##page.get_by_role("button", name="Checkout").click()
    page.locator(".btn.btn-success[type='button']").click()
    time.sleep(10)
   ##page.locator(".btn.btn-default").click()
    ##expect(page.get_by_text("ProtoCommerce Home"))
    ##page.get_by_text("Checkout").click()
    ##expect(page.locator("strong")).to_have_text("₹. 0")
    ##print("Cart is blank")



def test_childWindowHandle(page:Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")

    with page.expect_popup() as popup_info:
        page.locator("a[href*='documents-request']").click()
        child_page= popup_info.value
        text=child_page.locator(".red").text_content()
        print(text)
        ##str= text.split("at")
        words=text.split()[4]
        assert words== "mentor@rahulshettyacademy.com"

def test_framehandling(page:Page):
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    iframe=page.frame_locator("#courses-iframe")
    iframe.get_by_role("link", name="All Access plan").click()
    expect(iframe.get_by_text("Happy Subscibers!")).to_be_visible()




