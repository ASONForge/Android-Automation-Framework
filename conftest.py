
import pytest
from utilities.driver_factory import create_driver


@pytest.fixture
def driver():

    driver = create_driver()

    # Explicitly launch ZeroFit
    # driver.activate_app("com.crrepa.band.zerofit")

    yield driver

    driver.quit()
