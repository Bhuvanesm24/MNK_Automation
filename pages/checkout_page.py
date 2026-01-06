from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from faker import Faker

fake = Faker()

class CheckoutPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def complete_checkout(self):
        self.wait.until(EC.element_to_be_clickable(
            (By.ID, "add-to-cart-sauce-labs-backpack"))).click()

        self.driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
        self.wait.until(EC.element_to_be_clickable((By.ID, "checkout"))).click()

        self.wait.until(EC.visibility_of_element_located((By.ID, "first-name"))).send_keys(fake.first_name())
        self.driver.find_element(By.ID, "last-name").send_keys(fake.last_name())
        self.driver.find_element(By.ID, "postal-code").send_keys(fake.postcode())

        self.driver.find_element(By.ID, "continue").click()
        self.driver.find_element(By.ID, "finish").click()

    def get_success_message(self):
        return self.wait.until(
            EC.visibility_of_element_located((By.CLASS_NAME, "complete-header"))
        ).text
