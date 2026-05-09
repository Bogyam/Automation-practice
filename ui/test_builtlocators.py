from playwright.sync_api import expect,Page
import re

def test_1(page:Page):

    # page.get_by_alt_text
    page.goto("https://demo.nopcommerce.com/")
    logo=page.get_by_alt_text("nopCommerce demo store")
    expect(logo).to_be_visible()

    #page.get_by_text
    expect(page.get_by_text("Welcome to our store")).to_be_visible()
    expect(page.get_by_text(re.compile("Welcome"))).to_be_visible()


def test_2(page:Page):
    #page.get_by_role
    page.goto("https://demo.nopcommerce.com/login?returnUrl=%2F")
    expect(page.get_by_role("heading",name=re.compile("Welcome, Please Sign In!"))).to_be_visible()
    page.wait_for_timeout(5000)

    #get_by_label

    page.get_by_label("email").fill("parv@gmail.com")
    page.get_by_label("password").fill("123")
    page.wait_for_timeout(5000)

    #get_by_placeholder

    page.get_by_placeholder("Search store").fill("manchi phone okati")
    page.wait_for_timeout(5000)

def test_3(page:Page):

    # get_by_title
    page.goto("https://testautomationpractice.blogspot.com/p/playwrightpractice.html")
    expect(page.get_by_title("Home page link")).to_have_text("Home")
    page.wait_for_timeout(5000)

    # get_by_test_id
    expect(page.get_by_test_id("profile-name")).to_have_text("John Doe")
    page.wait_for_timeout(5000)

