from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

class LoginPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        self.url = "http://tatweer.fortiddns.com:41341/#/account/login"

        # Locators
        self.language = (By.XPATH,"//ul[@class='account-language-switch-list text-center ng-star-inserted']/li")
        #self.language2 = (By.XPATH,"//ul[contains(@class, 'account-language-switch-list')]//b[text()='English']")
        self.username_input = (By.XPATH, "//input[@id='username']")
        self.password_input = (By.XPATH, "//input[@name='password']")
        self.login_button = (By.XPATH, "//button[text()='Sign In']")
        self.home_tab = (By.XPATH,"//a[@href='#/app/home']")
        self.login_error = (By.XPATH,"//div[text()='Invalid user name or password']")
        

    def login(self,username,password):
        self.driver.get(self.url)

        WebDriverWait(self.driver, 10).until(
        EC.visibility_of_element_located(self.username_input)
    )
        self.driver.find_element(*self.language).click()
        WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(self.language))
        self.driver.find_element(*self.language).click()
        WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(self.username_input))
        self.driver.find_element(*self.username_input).clear()
        self.driver.find_element(*self.username_input).send_keys(username)
        self.driver.find_element(*self.password_input).clear()
        self.driver.find_element(*self.password_input).send_keys(password)
        self.driver.find_element(*self.login_button).click()


    def login_success(self):
             return self.is_element_present(self.home_tab)
    
    def login_invalid(self):
         return self.is_element_present(self.login_error)

    
