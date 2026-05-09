import pytest
from playwright.sync_api import Page ,expect

def test_button(page:Page):

    page.goto("https://testautomationpractice.blogspot.com/")

    male_radio=page.locator("#male")

    # visibility of the element and enabled or not
    expect(male_radio).to_be_visible()
    expect(male_radio).to_be_enabled()

    #male radio should not be checked

    expect(male_radio).not_to_be_checked()

    male_radio.check()

    # male radio to be checked
    expect(male_radio).to_be_checked()

    page.wait_for_timeout(3000)

