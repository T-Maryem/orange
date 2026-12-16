import pytest
from utils.driver_factory import DriverFactory

BASE_URL = "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login"


@pytest.fixture
def driver():

    driver = DriverFactory.get_driver()

    driver.get(BASE_URL)

    yield driver

    driver.quit()