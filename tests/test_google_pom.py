from pages.google_page import GooglePage

def test_google_title(driver):
    page = GooglePage(driver)
    page.open()
    assert "Fleet Management System" in page.get_title()
