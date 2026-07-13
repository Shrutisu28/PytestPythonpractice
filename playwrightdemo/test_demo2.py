import time

from playwright.sync_api import Page, expect


def test_draganddrop(page:Page):
    page.goto("https://www.globalsqa.com/demo-site/draganddrop")
    iframe=page.frame_locator(".demo-frame").nth(0)
    source=iframe.get_by_text("High Tatras 2")
    target=iframe.locator("#trash")
    source.drag_to(target)
    time.sleep(2)
    expect(target).to_contain_text("High Tatras 2")

def test_downloading(page:Page):
    page.goto("https://demoqa.com/upload-download")
    with page.expect_download() as new_download:
     page.get_by_role("button", name="Download"). click()
     d = new_download.value
     d.save_as("Downloads/test.jpg")
     print(d)

def test_uploading(page:Page):
    page.goto("https://demoqa.com/upload-download")
    page.locator("#uploadFile").set_input_files(r"C:\Users\Latitude\Downloads\sampleFile.jpeg")
    expect(page.locator("#uploadedFilePath")).to_contain_text("sampleFile.jpeg")
