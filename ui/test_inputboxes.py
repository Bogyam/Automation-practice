import pytest
from playwright.sync_api import Page , expect

def test_inputboxes(page: Page):

    page.goto("https://testautomationpractice.blogspot.com/")
    text_box=page.locator("#name")

    #visibility of the element and enabled or not
    expect(text_box).to_be_visible()
    expect(text_box).to_be_enabled()
    # check the attribute of the element

    expect(text_box).to_have_attribute('maxlength','15')

    # to get the attribute
    maxlength=text_box.get_attribute('maxlength')
    print(maxlength)
    expect(maxlength).to_be_an_integer()

    text_box.fill("praveen")

    page.wait_for_timeout(3000)

