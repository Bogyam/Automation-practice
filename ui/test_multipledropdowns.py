from operator import index

from playwright.sync_api import Page, expect

def test_singledropdown(page: Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    # for 3 ways we can select the dropdowns

    page.locator("#colors").select_option(["Red","Blue","Green"])#by label
    page.wait_for_timeout(3000)

    page.locator("#country").select_option(["Yellow","White"])#by value
    page.wait_for_timeout(3000)

    page.locator("#colors").select_option(index=[2,4])


    dropdown_option = page.locator("#colors>option")
    expect(dropdown_option).to_have_count(7)

    option_text = [  text.strip() for text in dropdown_option.all_text_contents()]
    print(option_text)

    for option in option_text:
        print(option)

    page.wait_for_timeout(5000)