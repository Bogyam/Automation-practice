import pytest
from playwright.sync_api import Page ,expect

def test_checkboxes(page):

    #select specific checkbox
    page.goto("https://testautomationpractice.blogspot.com/")
    page.locator("#sunday").click()
    page.wait_for_timeout(5000)

def test_checkboxes_enabled(page):
    #count the checkboxes

    page.goto("https://testautomationpractice.blogspot.com/")

    days=['sunday','monday','tuesday','wednesday','thursday','friday','saturday']

    checkboxes=[]

    checkboxes=[page.get_by_label(day) for day in days]
    print("checkboxes",len(checkboxes))


    #select the all the checkboxes
    for checkbox in checkboxes:
        checkbox.check()
        expect(checkbox).to_be_checked()
    page.wait_for_timeout(5000)

    # check the last 3 checkboxes
    for checkbox in checkboxes[-3:]:
        checkbox.check()
        expect(checkbox).not_to_be_checked()
        page.wait_for_timeout(5000)


    for checkbox in checkboxes:
        if checkbox.check():
            checkbox.uncheck()
            expect(checkbox).not_to_be_checked()
            page.wait_for_timeout(5000)


