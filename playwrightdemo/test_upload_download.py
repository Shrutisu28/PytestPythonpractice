from playwright.sync_api import Page


def test_upload_download(page: Page):
    page.goto("https://rahulshettyacademy.com/upload-download-test/")
    #page.set_input_files('input[type="file"]', r"C:\Users\Latitude\Downloads\download.xlsx")
    page.set_input_files()

    with page.expect_download() as download_info:
        page.get_by_text("Download").click()
        download = download_info.value

        download.save_as(
            "downloads/report.xlsx"
        )

page.set_input_files()