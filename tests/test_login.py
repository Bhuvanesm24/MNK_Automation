import json
from pages.login_page import LoginPage

def test_login(driver):
    config = json.load(open("config/config.json"))
    driver.get(config["url"])

    login = LoginPage(driver)
    login.login(config["username"], config["password"])

    assert login.is_login_successful()
    assert "Swag Labs" in driver.title
