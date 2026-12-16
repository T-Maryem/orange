from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class DashboardPage:

    DASHBOARD_HEADER = (
        By.XPATH,
        "//h6[text()='Dashboard']"
    )

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def is_dashboard_displayed(self):

        dashboard = self.wait.until(
            EC.visibility_of_element_located(
                self.DASHBOARD_HEADER
            )
        )

        return dashboard.is_displayed()