import pytest
import time
import os
from selenium import webdriver

@pytest.fixture
def driver():
    # Setup: start Chrome with ChromeOptions
    options = webdriver.ChromeOptions()
    driver = webdriver.Chrome(options=options)
    driver.maximize_window()
    
    yield driver  # Give the driver to the test

    # Teardown: close browser
    driver.quit()


# Hook that runs after each test
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    # Let pytest run the actual test first
    outcome = yield
    report = outcome.get_result()

    # Only take screenshots on test failure during the 'call' phase
    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")
        if driver:
            # Build the screenshot file name
            test_name = item.name.replace(" ", "_")
            screenshot_dir = os.path.join(os.path.dirname(__file__), "screenshots")
            os.makedirs(screenshot_dir, exist_ok=True)
            screenshot_path = os.path.join(screenshot_dir, f"{test_name}.png")

            driver.save_screenshot(screenshot_path)
            print(f"\n🔴 Screenshot saved to: {screenshot_path}")


def pytest_configure(config):
    timestamp = time.strftime("%Y-%m-%d_%H-%M-%S")
    config.option.htmlpath = f"reports/report_{timestamp}.html"