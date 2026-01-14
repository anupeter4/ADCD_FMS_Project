
from pages.login_page import LoginPage
from utils.data_loader import load_json_data
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import StaleElementReferenceException

import time


def login_with_role(driver, role):
    data = load_json_data("test_data/login_data.json")
    credentials = data.get(role)
    if not credentials:
        raise ValueError(f"No credentials found for role: {role}")
    
    login_page = LoginPage(driver)
    login_page.login(credentials["username"], credentials["password"])


def human_type(element, text, delay=0.2):
    for char in text:
        element.send_keys(char)
        time.sleep(delay)  # wait between keystrokes


def select_from_dropdown(driver, dropdown_locator, search_input_locator, option_text, results_locator, timeout=10):
    """
    Reusable helper to select an option from a searchable dropdown.
    """
    wait = WebDriverWait(driver, timeout)

    # Click the dropdown to activate it
    dropdown = wait.until(EC.element_to_be_clickable(dropdown_locator))
    dropdown.click()

    # Type into the search field
    search_input = wait.until(EC.presence_of_element_located(search_input_locator))
    search_input.clear()
    human_type(search_input,option_text)
    

    # Wait for options to appear
    options = wait.until(EC.presence_of_all_elements_located(results_locator))
    ActionChains(driver).move_to_element(options[0]).click().perform()
    print(f"Clicked first option: '{options[0].text}'")
    return True

    #if the exact match needs to be picked from the list
    # for option in options:
    #     if option_text.lower() in option.text.lower():
    #         option.click()
    #         return True

    raise Exception(f"No matching option found for '{option_text}' in dropdown.")


#scroll to view and handle stale element exception
def click_visible(driver,locator, timeout=10):
    wait = WebDriverWait(driver, timeout)
    element = wait.until(EC.element_to_be_clickable((locator)))
    try:
        driver.execute_script("arguments[0].scrollIntoView({behavior: 'instant', block: 'center'});", element)
        element.click()
    except StaleElementReferenceException:
        element = driver.find_element(locator)
        driver.execute_script("arguments[0].scrollIntoView({behavior: 'instant', block: 'center'});", element)
        element.click()

