import time

from playwright.sync_api import Page, expect

##frame
def test_framehandling(page:Page):
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    iframe=page.frame_locator("#courses-iframe")
    iframe.get_by_role("link", name="All Access plan").click()
    expect(iframe.get_by_text("Happy Subscibers!")).to_be_visible()

def test_dropdown(page:Page):
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    dropdown=page.locator("#dropdown-class-example")
    dropdown.select_option(value="option1")
    expect(dropdown).to_have_value("option1")
    print(dropdown.input_value())




def test_checkbox(page: Page):
        page.goto("https://rahulshettyacademy.com/AutomationPractice/")
        checkbox=  page.locator("#checkBoxOption2")
        checkbox.check()
        expect(checkbox).to_be_checked()
        print(checkbox.input_value())


def test_radio(page: Page):
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    page.locator("input[value='radio2']").check()

def test_suggestion(page: Page):
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    page.get_by_placeholder("Type to Select Countries"). fill("Po")
    page.get_by_text("Poland").click()

## mouse hover
def test_hover(page: Page):
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    page.locator("#mousehover").hover()
    top=page.get_by_role("link", name="Top")

    print(top.text_content())
    top.click()
    expect(page.get_by_text("Practice Page")).to_be_visible()

##hide/show
def test_hideshow(page: Page):
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    page.get_by_role("button", name="Show").click()
    textbox=page.get_by_placeholder("Hide/Show Example")
    expect(textbox).to_be_visible()
    page.get_by_role("button", name="Hide").click()
    expect(textbox).to_be_hidden()



def handledialog(dialog):
        print("Alertmessage:", dialog.message)
        dialog.accept()


def test_alert(page: Page):
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    page.on("dialog", handledialog)
    page.get_by_role("button", name="Confirm").click()
