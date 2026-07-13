from playwright.sync_api import Page, expect


def test_dropdown1(page:Page):
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    dropdown=page.locator("#dropdown-class-example")
    dropdown.select_option(value="option1")

def test_dropdown2(page:Page):
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    dropdown=page.locator("#dropdown-class-example")
    dropdown.select_option(label="Option1")

def test_dropdown3(page:Page):
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    dropdown=page.locator("#dropdown-class-example")
    dropdown.select_option(index=2)
    value=dropdown.input_value()
    print(value)
    expect(dropdown).to_have_value("option2")
## custom dropdown

def test_dropdown4(page:Page):
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    page.get_by_placeholder("Type to Select Countries").fill("ind")
    page.get_by_text("india").nth(1).click()

