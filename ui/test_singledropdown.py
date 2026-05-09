from playwright.sync_api import Page, expect

def test_singledropdown(page: Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    # for 3 ways we can select the dropdowns

    page.locator("#country").select_option("India") #by label
    page.locator("#country").select_option(label="India")


    page.locator("#country").select_option("France")#by value
    page.locator("#country").select_option(value="France")

    page.locator("#country").select_option(index=2)

    dropdown_option = page.locator("#country>option")
    expect(dropdown_option).to_have_count(10)

    option_text = [  text.strip() for text in dropdown_option.all_text_contents()]
    print(option_text)

    for option in option_text:
        print(option)

    page.wait_for_timeout(5000)
