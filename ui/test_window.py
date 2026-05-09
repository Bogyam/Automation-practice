from idlelib import browser

from playwright.sync_api import Page,expect

def test_window(page:Page):
    page.goto("https://demo.automationtesting.in/Windows.html")

    page.locator('//a/button[@class="btn btn-info"]').click()
    page.wait_for_timeout(5000)

    pages=page.context.pages

    print(len(pages))

    for i in pages:
        print(i)

    print(page.title())
    new_page = pages[1]
    new_page.bring_to_front()
    page.wait_for_timeout(5000)
    print(new_page.title())
    new_page.close()

    page.bring_to_front()
    page.wait_for_timeout(5000)


