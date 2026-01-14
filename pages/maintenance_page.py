
from utils.helpers import select_from_dropdown
from utils.helpers import click_visible
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import time
from datetime import datetime




class MaintenancePage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver
        self.url = "http://tatweer.fortiddns.com:41341/#/app/correctivemaintenanceplan"


        #locators
        self.newplan_button = (By.XPATH,"//button[text()=' New Plan ']")
        #self.newplan_button = (By.XPATH,"//button[text()=' خطة جديدة ']")

        self.jobcard_field = (By.XPATH,"//input[@formcontrolname='jobcardno']")
        self.vehicle_filter = (By.XPATH,"//app-filterable-select[@label='Vehicle Plate']")
        #self.vehicle_filter_search = (By.XPATH,"//div[@id='mat-select-38-panel']/div/div/div/input")
        self.vehicle_filter_search = (By.XPATH,"//div[contains(@id, 'mat-select')]/div/div/div/input")
        self.vehicle_filter_list = (By.XPATH,"//div[contains(@id, 'mat-select')]/div/div/mat-option")
        self.filter_search = (By.XPATH,"//app-filterable-select[@label='Progress Status']/parent::div/following-sibling::div/button")
        self.active_card = (By.XPATH,"//p[text()='Active']/parent::div")

        self.plan_title = (By.XPATH,"//input[@id='mat-input-0']")
        self.vehicle_plate = (By.XPATH,"//mat-select[@formcontrolname='vehiclePlateNo']")
        self.vehicle_list = (By.XPATH,"//div[@id='mat-select-18-panel']/mat-option")
        self.vehicle_search = (By.XPATH,"//div[@id='mat-select-18-panel']/input")

        self.contact_person = (By.XPATH,"//mat-select[@id='mat-select-24']")
        self.driver_search = (By.XPATH,"//div[@id='mat-select-24-panel']/div/div/div/input")
        self.driver_list = (By.XPATH,"//div[@id='mat-select-24-panel']/div/div/mat-option")

        self.region = (By.XPATH,"//mat-select[@id='mat-select-28']")
        self.region_search = (By.XPATH,"//div[@id='mat-select-28-panel']/div/div/div/input")
        self.region_list = (By.XPATH,"//div[@id='mat-select-28-panel']/div/div/mat-option")

        self.jobcard_type = (By.XPATH,"//mat-select[@id='mat-select-20']")
        self.jobcard_list_accident = (By.XPATH,"//div[@id='mat-select-20-panel']/mat-option[1]")

        self.workshop = (By.XPATH,"//mat-select[@id='mat-select-22']")
        self.workshop_search = (By.XPATH,"//div[@id='mat-select-22-panel']/mat-option/span/input")
        self.workshop_list = (By.XPATH,"//div[@id='mat-select-22-panel']/mat-option[2]")

        self.center = (By.XPATH,"//mat-select[@id='mat-select-22']")
        self.workshop_search = (By.XPATH,"//div[@id='mat-select-22-panel']/mat-option/span/input")
        self.workshop_list = (By.XPATH,"//div[@id='mat-select-22-panel']/mat-option[2]")

        self.phone = (By.XPATH,"//input[@id='mat-input-8']")
        self.odometer = (By.XPATH,"//input[@id='mat-input-9']")
        self.start_date = (By.XPATH,"//input[@id='mat-input-11']")
        self.end_date = (By.XPATH,"//input[@id='mat-input-12']")
        self.add_task = (By.XPATH,"//button[text()=' Add Task ']")
        #self.add_task = (By.XPATH,"//button[text()=' اضافة مهمة ']")
        self.maintenance_type = (By.XPATH,"//mat-select[@id='mat-select-30']")
        self.maintenance_type_search = (By.XPATH,"//div[@id='mat-select-30-panel']/mat-option[1]/span/input")
        self.maintenance_type_list = (By.XPATH,"//div[@id='mat-select-30-panel']/mat-option[2]")

        self.type_save_button = (By.XPATH,"//button[text()=' Save']")
        self.submit_button = (By.XPATH,"//button[text()=' Submit ']")

        self.next_page = (By.XPATH,"//button[@aria-label='Next page']")


    def load(self):
        self.driver.get(self.url)
        # WebDriverWait(self.driver, 10).until(
        #     EC.visibility_of_element_located(self.newplan_button)
        # )
   
    def create_plan(self,plantitle,phone,odometer,start_date,end_date):
            
            self.driver.get(self.url)
            time.sleep(1)
            WebDriverWait(self.driver, 10).until(
               EC.visibility_of_element_located(self.newplan_button))
            self.driver.find_element(*self.newplan_button).click()
            self.driver.find_element(*self.plan_title).clear()
            self.driver.find_element(*self.plan_title).send_keys(plantitle)
            self.driver.find_element(*self.phone).clear()
            self.driver.find_element(*self.phone).send_keys(phone)
            self.driver.find_element(*self.odometer).clear()
            self.driver.find_element(*self.odometer).send_keys(odometer)
            self.driver.find_element(*self.start_date).clear()
            self.driver.find_element(*self.start_date).send_keys(start_date)
            self.driver.find_element(*self.end_date).clear()
            self.driver.find_element(*self.end_date).send_keys(end_date)
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            self.driver.find_element(*self.jobcard_field).clear()
            self.jobcard_number = f"job_{timestamp}"
            self.driver.find_element(*self.jobcard_field).send_keys(self.jobcard_number)
           
            select_from_dropdown(self.driver,self.vehicle_plate,self.vehicle_search,"2-8898",self.vehicle_list)
            select_from_dropdown(self.driver,self.contact_person,self.driver_search,"707",self.driver_list)
            select_from_dropdown(self.driver,self.region,self.region_search,"Abu Dhabi",self.region_list)
            select_from_dropdown(self.driver,self.workshop,self.workshop_search,"Workshop1",self.workshop_list)
            WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(self.jobcard_type))
            self.driver.find_element(*self.jobcard_type).click()
            self.driver.find_element(*self.jobcard_list_accident).click()
            #print(f"Element is: {self.jobcard_field}")
            
            click_visible(self.driver,self.add_task)
            select_from_dropdown(self.driver,self.maintenance_type,self.maintenance_type_search,"Tire",self.maintenance_type_list)
            self.driver.find_element(*self.type_save_button).click()
            WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(self.submit_button))
            WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(self.submit_button))
            time.sleep(1)
            click_visible(self.driver,self.submit_button)
            time.sleep(1)
            self.validate_plan(self.jobcard_number)
           
            
            
    def validate_plan(self,jobcard_number):
         self.driver.get(self.url)
         time.sleep(1)
         select_from_dropdown(self.driver,self.vehicle_filter,self.vehicle_filter_search,"2-8898",self.vehicle_filter_list)
         WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(self.filter_search))
         self.driver.find_element(*self.filter_search).click()
         self.driver.find_element(*self.active_card).click()
         click_visible(self.driver,self.next_page)
         while True:
        # Check if job card is present on current page
            if self.is_element_present((By.XPATH, f"//table//tr[td[contains(text(), '{jobcard_number}')]]")):
                return True
        
        # Find the "Next" button
            next_button = self.driver.find_element(*self.next_page)
            
        
        # Check if disabled
            if "disabled" in next_button.get_attribute("class"):
                break
        
            next_button.click()
         assert self.is_element_present((By.XPATH,f"//table//tr[td[contains(text(), '{jobcard_number}')]]")),f"Job card number '{jobcard_number}' not found in the table."
         print(f"Job card number '{jobcard_number}' found in the table.")











