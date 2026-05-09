from playwright.sync_api import sync_playwright

def test_download():

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)

        context = browser.new_context(accept_downloads=True)
        page = context.new_page()

        page.goto("https://example.com/download")

        with page.expect_download() as download_info:
            page.locator("#downloadBtn").click()

        download = download_info.value
        download.save_as("testdata/sample.pdf")

        browser.close()