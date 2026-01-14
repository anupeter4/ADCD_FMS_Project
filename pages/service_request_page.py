from utils.helpers import select_from_dropdown, click_visible
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

class ServiceRequestPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        self.url = "http://tatweer.fortiddns.com:41341/#/app/service-vehicle-requests"

        # Define locators specific to the Service Request Page here
        self.create_servicerequest = (By.XPATH, "//button[text()=' Create Service Vehicle Request']")
        self.vehicle_category = (By.XPATH, "//mat-label[text()='Vehicle Category']/parent::label/following-sibling::mat-select")
        self.vehicle_category_search = (By.XPATH, "//div[contains(@id, 'mat-select')]/div/div/div/input")
        self.vehicle_category_list = (By.XPATH, "//div[contains(@id, 'mat-select')]/div/div/mat-option")
        self.phone_number = (By.XPATH, "//mat-label[text()='Phone Number']/parent::label/following-sibling::input")
        self.remarks = (By.XPATH, "//mat-label[text()='Remarks']/parent::label/following-sibling::textarea")
        self.submit = (By.XPATH, "//button[text()='Submit']")

        self.action_button = (By.XPATH, "//td[text()=' Fire Dept ']/following-sibling::td[6]/div/button")
        self.approve_reject_action = (By.XPATH, "//span[text()='Approve/Reject']/parent::span/parent::button")
        self.vehicle = (By.XPATH, "//mat-label[text()='Vehicle']/parent::label/following-sibling::mat-select")
        self.vehicle_search = (By.XPATH, "//div[contains(@id, 'mat-select')]/div/div/div/input")
        self.vehicle_list = (By.XPATH, "//div[contains(@id, 'mat-select')]/div/div/mat-option")
        self.approve_button = (By.XPATH, "//button[text()=' Approve']")
        self.yes_button = (By.XPATH, "//button[contains(text(),'Yes')]")

    
    def create_service_request(self, phonenumber, remarks):

        self.driver.get(self.url)
        time.sleep(2)
        print(f'current url: {self.driver.current_url}')
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.create_servicerequest)
        )
   
        self.driver.find_element(*self.create_servicerequest).click()
        time.sleep(1)
        select_from_dropdown(self.driver, self.vehicle_category, self.vehicle_category_search, "Light Vehicle", self.vehicle_category_list)
        self.driver.find_element(*self.phone_number).send_keys(phonenumber)
        self.driver.find_element(*self.remarks).send_keys(remarks)
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.submit)
        )
   
        self.driver.find_element(*self.submit).click()
        # Wait for submission to complete, e.g., wait for a success message or overlay to disappear
        WebDriverWait(self.driver, 10).until(EC.invisibility_of_element_located((By.XPATH, "overlay_xpath")))
        time.sleep(2)  # Additional wait to ensure the request is processed

    def approve_service_request(self):
        print(f"Navigating to: {self.url}")
        self.driver.get(self.url)
        time.sleep(2)
        print(f"Current URL after navigation: {self.driver.current_url}")
        try:
            WebDriverWait(self.driver, 10).until(
                EC.visibility_of_element_located(self.action_button)
            )
            click_visible(self.driver, self.action_button)
            time.sleep(1)
            click_visible(self.driver, self.approve_reject_action)
            time.sleep(1)
            select_from_dropdown(self.driver, self.vehicle, self.vehicle_search, "10-8799", self.vehicle_list)
            click_visible(self.driver, self.approve_button)
            WebDriverWait(self.driver, 10).until(
                EC.element_to_be_clickable(self.yes_button))
            click_visible(self.driver, self.yes_button)
            # Wait for approval to complete, e.g., wait for a success message or overlay to disappear
            WebDriverWait(self.driver, 10).until(EC.invisibility_of_element_located((By.XPATH, "overlay_xpath")))
            time.sleep(2)  # Additional wait to ensure the approval is processed
        except Exception as e:
            print(f"Error during approve_service_request: {e}")