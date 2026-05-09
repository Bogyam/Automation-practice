from playwright.sync_api import Page, expect

def test_dialogbox(page: Page):

    text_alert = []

    def handle_dialog(dialog):
        text_alert.append(dialog.message)
        dialog.dismiss()   # cancel alert

    page.goto("https://demo.automationtesting.in/Alerts.html")

    # Click "Alert with OK & Cancel" tab (CSS)
    page.locator('a[href="#CancelTab"]').click()

    # Register dialog handler
    page.on("dialog", handle_dialog)

    # Click the button that triggers alert (CSS)
    page.locator('#CancelTab button').click()

    # Validate alert message
    print(text_alert[0])
    assert "Press a Button" in text_alert[0]

