from playwright.sync_api import Page, expect

def test_dropdown(page: Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    dropdown_option = page.locator("#colors>option")
    #dropdown_option = page.locator("#animals>option")

    option_text= [text.strip() for text in dropdown_option.all_text_contents()]

    original_list = option_text.copy()
    sorted_list = sorted(original_list)

    if original_list == sorted_list:
        print("YES")
    else:
        print("NO")

    page.wait_for_timeout(3000)
