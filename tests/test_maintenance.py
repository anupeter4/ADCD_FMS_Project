from pages.maintenance_page import MaintenancePage
from pages.login_page import LoginPage
from utils.helpers import login_with_role
from utils.data_loader import load_json_data
import pytest

@pytest.mark.parametrize("plan", ["plan for 8898"])
@pytest.mark.parametrize("phone_number", ["0563262050"])
@pytest.mark.parametrize("odometer", ["15000"])
@pytest.mark.parametrize("start_date", ["9/10/2025"])
@pytest.mark.parametrize("end_date", ["9/15/2025"])
@pytest.mark.parametrize("role", ["valid_login_admin"])




def test_create_plan(driver,role,plan,phone_number,odometer,start_date,end_date):
    
    login_page = LoginPage(driver)
    login_with_role(driver,role)
    assert login_page.login_success()
    maintenance_page = MaintenancePage(driver)
    #maintenance_page.find_jobcard_in_grid("1757575845064")
    maintenance_page.create_plan(plan,phone_number,odometer,start_date,end_date)
    
    


    