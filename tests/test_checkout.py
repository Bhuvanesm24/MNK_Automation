import json
from pages.login_page import LoginPage
from pages.checkout_page import CheckoutPage

def test_checkout(driver):
    config = json.load(open("config/config.json"))
    driver.get(config["url"])

    LoginPage(driver).login(config["username"], config["password"])
    checkout = CheckoutPage(driver)
    checkout.complete_checkout()

    assert "thank you" in checkout.get_success_message().lower()

