from playwright.sync_api import Page, expect

import os

def test_fileupload(page: Page):

    page.goto("https://demo.automationtesting.in/FileUpload.html")

    # Build absolute path (best practice)
    file_path = os.path.join(os.getcwd(), "ui/sample.txt.py")

    page.locator("#input-4").set_input_files(file_path)

    expect(page.locator("#input-4")).to_be_visible()

    page.wait_for_timeout(5000)