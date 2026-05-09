import pytest
from playwright.sync_api import Page,expect

def test_Xpath_locators(page: Page):
    page.goto("https://demowebshop.tricentis.com/")

    #1.absoulte xpath (full xpath)
    logo=page.locator("//html[1]/body[1]/div[4]/div[1]/div[1]/div[1]/a[1]/img[1]")
    expect(logo).to_be_visible()

def test_Xpath_locators_2(page:Page):

    # 2.Relative Xpath : //tagname[@attribute="value"]
    page.goto("https://demowebshop.tricentis.com/")
    logo2=page.locator("//img[@alt='Tricentis Demo Web Shop']")
    expect(logo2).to_be_visible()
    page.wait_for_timeout(5000)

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

def test_Xpath_locators_4(page:Page):

    # [starts-with(@attribute,'search')]
    page.goto("https://demowebshop.tricentis.com/")
    products=page.locator("//h2//a[starts-with(@href,'/build')]")
    products_count= products.count()
    expect(products).to_have_count(products_count)

def test_Xpath_locators_5(page:Page):

    #//path[@text()='Register']
    page.goto("https://demowebshop.tricentis.com/")
    regi=page.locator("//a[text()='Register']")
    expect(regi).to_be_visible()

def test_Xpath_locators_6(page:Page):

    #xpath with last

    page.goto("https://demowebshop.tricentis.com/")
    last=page.locator("//div[@class='column follow-us']//li[last()]")
    expect(last).to_have_text("Google+")

    # xpath with position()

    twitter_link=page.locator("//div[@class='column follow-us']//li[position()=2]")
    expect(twitter_link).to_have_text("Twitter")
    page.wait_for_timeout(5000)
