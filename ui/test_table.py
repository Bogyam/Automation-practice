from playwright.sync_api import Page, expect

def test_table(page: Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    table = page.locator("table[name='BookTable'] tbody")

    expect(table).to_be_visible()

    # Count total rows
    rows = table.locator("tr")
    rows_count = rows.count()

    print("Row count:", rows_count)

    # Correct assertion
    assert rows_count == 7

    #2.count total number of columns
    columns =rows.locator("table[name='BookTable'] tbody tr th")
    columns_count = columns.count()
    print("Column count:", columns_count)

    #3.read all the data from the 2 row of the table
    second_row_data = rows.nth(1).locator("td")
    second_data=second_row_data.all_inner_texts()
    print("Second row data:", second_row_data)

    #4.print all the data from the table expect headers
    all_row_data = rows.all()

    for row in all_row_data[1:]:
        row_data = row.locator("td").all_inner_texts()
        print(row_data)


    #5.print book name whose author name is mukesh
    for row in all_row_data[1:]:
        authorname=row.locator("td").nth(1).inner_text()
        if authorname=="Mukesh":
            bookname=row.locator("td").nth(0).inner_text()
            print(f"{authorname},{bookname}")


    #6. total price
    total_price=0
    for row in all_row_data[1:]:
        total=row.locator("td").nth(3).inner_text()
        total_price=total_price+int(total)
        print(total_price)

    page.wait_for_timeout(5000)




