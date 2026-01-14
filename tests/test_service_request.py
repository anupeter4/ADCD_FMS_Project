import pytest
from utils.helpers import login_with_role
from pages.service_request_page import ServiceRequestPage
from pages.login_page import LoginPage
from selenium.webdriver.common.by import By
import time

@pytest.mark.parametrize("fire_dept_role", ["valid_login_deptuser"])
@pytest.mark.parametrize("opadmin_role", ["valid_login_opadmin"])
@pytest.mark.parametrize("phone", ["0563262050"])
@pytest.mark.parametrize("remarks", ["test service request"])

def test_service_request_flow(driver, fire_dept_role, opadmin_role,phone,remarks):
	# # Login as fire_dept and create service request
	login_with_role(driver, fire_dept_role)
	login_page = LoginPage(driver)
	assert login_page.login_success()
	time.sleep(1)
	sr_page = ServiceRequestPage(driver)
	sr_page.create_service_request(phone,remarks)

	# #Logout (if needed, implement logout logic here)
	driver.delete_all_cookies()

	# Login as operation admin and approve the request
	login_with_role(driver, opadmin_role)
	assert login_page.login_success()
	sr_page = ServiceRequestPage(driver)
	sr_page.approve_service_request()
