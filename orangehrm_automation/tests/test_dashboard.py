from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage


def test_dashboard_loaded(driver):

    login = LoginPage(driver)
    login.login("Admin", "admin123")

    print("Current URL:", driver.current_url)

    dashboard = DashboardPage(driver)

    assert dashboard.is_dashboard_displayed()