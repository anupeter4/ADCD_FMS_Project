# Copilot Instructions for Selenium Automation Project

## Project Overview
This repository is a Selenium-based automation testing suite for web applications, using Python and Pytest. The codebase is organized by page objects, test data, helpers, and test scripts, following the Page Object Model (POM) pattern.

## Architecture & Key Components
- **pages/**: Contains page object classes (e.g., `base_page.py`, `login_page.py`, `maintenance_page.py`). Each page encapsulates locators and actions for a specific UI screen.
- **tests/**: Contains test scripts, typically using Pytest. Tests use fixtures and helpers to drive browser automation.
- **utils/**: Shared utilities, including:
  - `data_loader.py`: Loads test data from JSON files, supports case-key selection.
  - `helpers.py`: Common actions (login by role, dropdown selection, human typing simulation).
- **test_data/**: Stores JSON files for test data, keyed by scenario (e.g., `login_data.json`).
- **conftest.py**: Defines the `driver` fixture (using Chrome via `webdriver_manager`), and a Pytest hook for screenshot capture on test failure.
- **pytest.ini**: Configures Pytest to run tests in `tests/` and generate HTML reports.
- **run_tests.bat**: Windows batch script to run all tests and pause for review.

## Developer Workflows
- **Run all tests:**
  - Use `run_tests.bat` or run `pytest` in the root directory.
  - HTML reports are generated as `report.html` in the `reports/` folder.
- **Test data selection:**
  - Use `load_json_data(file_path, case_key)` to load scenario-specific data.
  - Example: `login_with_role(driver, "valid_login_admin")` loads credentials from `login_data.json`.
- **Screenshots on failure:**
  - Screenshots are saved to `screenshots/` with the test name on failure (see `conftest.py`).

## Patterns & Conventions
- **Page Object Model:**
  - Each page class inherits from `BasePage` and exposes locators and actions.
  - Use helper functions for common UI interactions (dropdowns, typing, login).
- **Test Parameterization:**
  - Use `pytest.mark.parametrize` for scenario-driven tests (see `test_login.py`, `test_maintenance.py`).
- **Selectors:**
  - Prefer XPath for locators, with fallback to English/Arabic text as needed.
- **Data-driven testing:**
  - Test data is loaded dynamically via helpers and utilities.

## Integration Points
- **External dependencies:**
  - Selenium, Pytest, `webdriver_manager` (Chrome), and standard Python libraries.
- **Reports:**
  - HTML reports are generated for each test run.

## Example: Login Test
```python
@pytest.mark.parametrize("role", ["valid_login_admin"])
def test_valid_login(driver, role):
    login_with_role(driver, role)
    login_page = LoginPage(driver)
    assert login_page.login_success()
```

## Quick Start
1. Place test data in `test_data/`.
2. Write page objects in `pages/`.
3. Write tests in `tests/`, using fixtures and helpers.
4. Run tests via `run_tests.bat` or `pytest`.

## References
- See `README.md` for RBAC/data loader patterns and UI interaction tips.
- See `conftest.py` for driver setup and screenshot logic.
- See `utils/` for reusable helpers.

---
*Update this file as project conventions evolve. Feedback welcome!*
