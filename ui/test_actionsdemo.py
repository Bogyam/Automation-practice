from playwright.sync_api import Page

def test_actionsdemo(page: Page):
    page.goto("https://demo.automationtesting.in/FileUpload.html")
    #Hover action
    page.locator("//a[text()='SwitchTo']").hover()
    #single click action
    page.locator("//a[text()='SwitchTo']").click()
    page.wait_for_timeout(5000)
    page.screenshot(path="./screenshot.png")
def test_screenshot(page: Page):
    page.goto("https://demoqa.com/buttons")

    page.locator("#doubleClickBtn").dblclick()
    page.wait_for_timeout(5000)

    page.locator("#rightClickBtn").click(button="right")
    page.wait_for_timeout(5000)

def test_drag_and_drop(page: Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    page.locator("#draggable").drag_to(page.locator("#droppable"))
    page.wait_for_timeout(5000)





