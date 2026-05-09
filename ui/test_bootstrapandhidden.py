from playwright.sync_api import Page, expect


def test_bootstrapandhidden(page: Page):
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/dashboard/index")

    page.locator("input[name='username']").fill("Admin")
    page.locator("input[name='password']").fill("admin123")
    page.locator("button[type='submit']").click()
    #click on Pim

    page.get_by_text("PIM").click()
    #click on jobtitle dropdown
    page.locator("form i").nth(2).click()
    page.wait_for_timeout(3000)
    #capture all the options from dropdown
    options = page.locator("div[role='listbox'] span")

    count=options.count()
    print("number of options: ",count)

    expect(options).to_have_count(count)

    print("all the texts",options.all_text_contents())
    page.wait_for_timeout(3000)
    #print all the text content
    for i in range(count):
        print(options.nth(i).text_content())

    for i in range(count):
        text=options.nth(i).text_content()
        if text =="Test Engineer":
            options.nth(i).click()
            break
    page.wait_for_timeout(3000)








