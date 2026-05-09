from playwright.sync_api import Page , expect

def test_1(page:Page):
    page.goto("https://www.amazon.in/")
    page.wait_for_timeout(500)
    expect(page).to_have_url("https://www.amazon.in/")
def test_2(page:Page):
    page.goto("https://www.amazon.in/")
    mytitle = page.title()
    page.wait_for_timeout(500)
    expect(page).to_have_title(mytitle)




