from utils.helpers import select_from_dropdown
from utils.helpers import click_visible
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import time
from datetime import datetime

class VehiclePage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        self.url = "http://tatweer.fortiddns.com:41341/#/app/createvehicle"

        # Define locators specific to the Vehicle Page here
        self.add_vehicle_button = (By.XPATH, "//button[text()=' Create New Vehicle ']")
        self.vehicle_make = (By.XPATH, "//mat-label[text()='Vehicle Make']/parent::label/following-sibling::mat-select")
        self.vehicle_make_search = (By.XPATH, "//div[contains(@id, 'mat-select')]/div/div/div/input")
        self.vehicle_make_list = (By.XPATH, "//div[contains(@id, 'mat-select')]/div/div/mat-option")
        self.vehicle_model = (By.XPATH, "//mat-label[text()='Vehicle Model']/parent::label/following-sibling::mat-select")
        self.vehicle_model_search = (By.XPATH, "//div[contains(@id, 'mat-select')]/div/div/div/input")
        self.vehicle_model_list = (By.XPATH, "//div[contains(@id, 'mat-select')]/div/div/mat-option")
        self.nat_work = (By.XPATH, "//mat-label[text()='Nature Of Work']/parent::label/following-sibling::mat-select")
        self.nat_search = (By.XPATH, "//div[contains(@id, 'mat-select')]/div/div/div/input")
        self.nat_list = (By.XPATH, "//div[contains(@id, 'mat-select')]/div/div/mat-option")
        self.region = (By.XPATH, "//mat-label[text()='Region']/parent::label/following-sibling::mat-select")
        self.region_auh = (By.XPATH, "//div[contains(@id, 'mat-select')]/div/div/mat-option[1]")
        self.forward_btn1 = (By.XPATH, "//mat-icon[text()='arrow_forward']/parent::button")
        self.plate_no = (By.XPATH, "//input[@formcontrolname='licensePlate']")
        self.place_issue = (By.XPATH, "//mat-label[text()='Place Of Issue']/parent::label/following-sibling::mat-select")
        self.issueplace_auh = (By.XPATH, "//div[contains(@id, 'mat-select')]/div/div/mat-option[1]")
        self.plate_category = (By.XPATH, "//mat-label[text()='Plate Category']/parent::label/following-sibling::mat-select")
        self.plate_category_search = (By.XPATH, "//div[contains(@id, 'mat-select')]/div/div/div/input")
        self.plate_category_list = (By.XPATH, "//div[contains(@id, 'mat-select')]/div/div/mat-option")
        self.plate_code = (By.XPATH, "//mat-label[text()='Plate Code']/parent::label/following-sibling::mat-select")
        self.plate_code_select = (By.XPATH, "//div[contains(@id, 'mat-select')]/div/div/mat-option[1]")

        self.reg_date = (By.XPATH, "//input[@formcontrolname='vehicleLicenseRegisterationDate']")
        self.exp_date = (By.XPATH, "//input[@formcontrolname='vehicleLicenseExpiryDate']")
        self.ins_date = (By.XPATH, "//input[@formcontrolname='vehicleInssuranceStartDate']")
        self.ins_exp_date = (By.XPATH, "//input[@formcontrolname='vehicleInssuranceExpiryDate']")
        self.forward_btn2 = (By.XPATH, "//mat-icon[text()=' arrow_forward']/parent::button")
        self.submit_btn = (By.XPATH, "")
        


        self.vehicle_category_search = (By.XPATH, "//div[contains(@id, 'mat-select')]/div/div/div/input")
        self.vehicle_category_list = (By.XPATH, "//div[contains(@id, 'mat-select')]/div/div/mat-option")
        self.vehicle_number = (By.XPATH, "//mat-label[text()='Vehicle Number']/parent::label/following-sibling::input")
        self.chassis_number = (By.XPATH, "//mat-label[text()='Chassis Number']/parent::label/following-sibling::input")
        self.make = (By.XPATH, "//mat-label[text()='Make']/parent::label/following-sibling::input")
        self.model = (By.XPATH, "//mat-label[text()='Model']/parent::label/following-sibling::input")
        self.year = (By.XPATH, "//mat-label[text()='Year']/parent::label/following-sibling::input")
        self.submit = (By.XPATH, "//button[text()='Submit ']")

    def add_vehicle(self, vehicle_number, chassis_number, make, model, year):
        self.driver.get(self.url)
        time.sleep(2)
        print(f'Current URL: {self.driver.current_url}')
        
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.add_vehicle_button)
        )
        
        self.driver.find_element(*self.add_vehicle_button).click()
        time.sleep(1)
        
        select_from_dropdown(self.driver, self.vehicle_category, self.vehicle_category_search, "Light Vehicle", self.vehicle_category_list)
        
        self.driver.find_element(*self.vehicle_number).send_keys(vehicle_number)
        self.driver.find_element(*self.chassis_number).send_keys(chassis_number)
        self.driver.find_element(*self.make).send_keys(make)
        self.driver.find_element(*self.model).send_keys(model)
       