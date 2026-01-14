from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support.ui import Select

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.timeout = 10

    def open_url(self, url):
        self.driver.get(url)

    def is_element_present(self, locator, timeout=None):
        try:
            WebDriverWait(self.driver, timeout or self.timeout).until(
                EC.presence_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    def wait_until_visible(self, locator, timeout=None):
        return WebDriverWait(self.driver, timeout or self.timeout).until(
            EC.visibility_of_element_located(locator)
        )

    def click(self, locator):
        self.wait_until_visible(locator).click()

    def enter_text(self, locator, text):
        el = self.wait_until_visible(locator)
        el.clear()
        el.send_keys(text)
        
    def get_element_text(self, locator):
        """Wait for element to be visible, then return its text"""
        return self.wait_until_visible(locator).text

    def get_element_attribute(self, locator, attribute):
        """Get any attribute from an element (like href, class, value, etc.)"""
        return self.wait_until_visible(locator).get_attribute(attribute)

    def is_text_present(self, locator, expected_text):
        """Check if element text contains expected string"""
        actual_text = self.get_element_text(locator)
        return expected_text in actual_text

    def is_element_visible(self, locator, timeout=None):
        """Returns True if element is visible on the page within timeout"""
        try:
            self.wait_until_visible(locator, timeout)
            return True
        except TimeoutException:
            return False
        
    def take_screenshot(self, path):
        self.driver.save_screenshot(path)

    def go_to(self, url):
        self.driver.get(url)
# Dropdown selections
    def select_dropdown_by_visible_text(self, locator, text):
        """
        Select an option from a dropdown by visible text.

        :param locator: tuple (By.ID, "dropdown_id") locator of the <select> element
        :param text: the visible text of the option to select
        """
        dropdown_element = self.driver.find_element(*locator)
        select = Select(dropdown_element)
        select.select_by_visible_text(text)

   
    
