import pytest
from utilities.driver_factory import create_driver


@pytest.fixture
def driver():

    # Start Appium session
    driver = create_driver()

    yield driver

    # Close Appium session after test
    driver.quit()