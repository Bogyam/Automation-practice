from playwright.sync_api import Page

def test_copy_paste(page: Page):

    page.goto("https://testautomationpractice.blogspot.com/")

    input_box = page.locator("#name")

    input_box.fill("Playwright")

    # Select all
    input_box.press("Control+A")

    # Copy
    input_box.press("Control+C")

    # Move focus
    page.keyboard.press("Tab")

    # Paste
    page.keyboard.press("Control+V")

    page.wait_for_timeout(3000)