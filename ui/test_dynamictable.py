from playwright.sync_api import Page, expect

def test_dynamictable(page:Page):
    page.goto("https://practice.expandtesting.com/dynamic-table")

    #loacte the table
    table = page.locator("table.table tbody")
    expect(table).to_be_visible()

    #capture all the data from the table
    rows=table.locator("tr").all()

    cpu_load=""
    for row in rows:
        product_name=row.locator("td").nth(0).inner_text()
        if product_name=="Chrome":
            cpu_load=row.locator("td:has-text('%')").inner_text()
            print(cpu_load)
            break
    expect(page.locator("#chrome-cpu")).to_contain_text(cpu_load)
    page.wait_for_timeout(5000)



