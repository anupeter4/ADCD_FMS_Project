
#from selenium.webdriver.chrome.webdriver import WebDriver
from pages.login_page import LoginPage
from utils.helpers import login_with_role
from utils.data_loader import load_json_data
import pytest

@pytest.mark.parametrize("role", ["valid_login_admin"])




def test_valid_login(driver,role):
    
    login_with_role(driver,role)
    login_page = LoginPage(driver)
    assert login_page.login_success()

def test_invalid_login(driver):
    login_data = load_json_data("test_data/login_data.json","invalid_login")
    login_page = LoginPage(driver)
    login_page.login(login_data["username"],login_data["password"])
    assert login_page.login_invalid()
    




    
