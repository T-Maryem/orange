from pages.login_page import LoginPage

    
def test_valid_login(driver):

    print("URL:", driver.current_url)

    login_page = LoginPage(driver)

    login_page.login(
        "Admin",
        "admin123"
    )

    print("URL after login:", driver.current_url)

    assert "dashboard" in driver.current_url.lower()





