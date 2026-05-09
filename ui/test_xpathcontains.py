import pytest
from playwright.sync_api import Page,expect


def test_Xpath_locators_3(page:Page):

    #xpath contains //tagnameor path [contains(@attribute,'search')]

    page.goto("https://demowebshop.tricentis.com/")
    products=page.locator("//h2//a[contains(@href,'computer')]")
    products_count= products.count()
    expect(products).to_have_count(products_count)

    print("product first content",products.first.text_content())
    print("product second content",products.last.text_content())
    print("product last content",products.nth(2).text_content())
    print("product last content",products.all_text_contents())
    page.wait_for_timeout(5000)
