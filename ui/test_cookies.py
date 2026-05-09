from playwright.sync_api import Page, expect

def test_cookies(page: Page):

    page.goto("https://www.redbus.in/")

    # Get cookies
    my_cookies = page.context.cookies()
    print("Before clear:", my_cookies)

    # Clear cookies
    page.context.clear_cookies()

    # Check again
    print("After clear:", page.context.cookies())

    # Add new cookie (FIXED)
    page.context.add_cookies([
        {
            "name": "praveen",
            "value": "hyd",
            "domain": "www.redbus.in",
            "path": "/"
        }
    ])

    # Verify new cookies
    new_cookies = page.context.cookies()
    print("After adding:", new_cookies)
    page.wait_for_timeout(5000)

    page.screenshot(path="./screenshot.png")
