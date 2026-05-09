from playwright.sync_api import Page, expect

def test_nth(page: Page):
    page.goto("https://demowebshop.tricentis.com/")

    products=page.locator(".product-item") # 6 products

    #1) inner_text() and text_content()
    #print("using text content",products.nth(1).text_content())
    #print("using inner text",products.inner_text())
    '''count=products.count()
    for i in range(count):
       products_name= products.nth(1).inner_text()
       print(products_name)
    page.wait_for_timeout(5000)'''

    # by using all() it will moves to locator to list
    products_locators=products.all()

    print(products_locators[1].inner_text())

    for locator in products_locators:
        print(locator.inner_text())

