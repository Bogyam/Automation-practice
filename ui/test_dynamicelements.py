import pytest
from playwright.sync_api import Page , expect

def test_dynamicelements(page: Page):

    page.goto("https://testautomationpractice.blogspot.com/p/playwrightpractice.html")

    for i in range(5):
        page.locator("//button[@name='start' or @name='stop']").click()

    # //button[contains(@name,'st')]
    #//button[start-with(@name,'st')]
    #//button[text()='start' or text()='stop']

def test_dynamicelements2(page: Page):
    #button[name^='st'] start with
    #button[name$='st'] ends with

    page.goto("https://testautomationpractice.blogspot.com/p/playwrightpractice.html")
    page.locator("button[name*='st']").click() # anywhere
    page.wait_for_timeout(5000)






