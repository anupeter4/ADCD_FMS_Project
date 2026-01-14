from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

def test_google_title():
    # Setup browser
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

    # Open Google
    driver.get("http://tatweer.fortiddns.com:41341/#/account/login")

    # Check if title contains 'Google'
    assert "Fleet Management System" in driver.title

    # Close browser
    driver.quit()
