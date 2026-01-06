from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)
driver.maximize_window()

# Open site
driver.get("https://www.saucedemo.com/")

# ---------- Login ----------
wait.until(EC.visibility_of_element_located((By.ID, "user-name"))).send_keys("standard_user")
driver.find_element(By.ID, "password").send_keys("secret_sauce")
driver.find_element(By.ID, "login-button").click()

# ---------- Add to cart ----------
wait.until(EC.element_to_be_clickable(
    (By.ID, "add-to-cart-sauce-labs-backpack"))).click()

# ---------- Cart ----------
driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()

# ---------- Checkout ----------
wait.until(EC.element_to_be_clickable((By.ID, "checkout"))).click()

# ---------- Fill form ----------
wait.until(EC.visibility_of_element_located((By.ID, "first-name"))).send_keys("bhuvanes")
driver.find_element(By.ID, "last-name").send_keys("M")
driver.find_element(By.ID, "postal-code").send_keys("600100")

driver.find_element(By.ID, "continue").click()

# ---------- Screenshot (payment/overview page) ----------
time.sleep(1)
driver.save_screenshot("payment_page.png")

# ---------- Finish ----------
driver.find_element(By.ID, "finish").click()

# ---------- Print thank you message ----------
thank_you = wait.until(EC.visibility_of_element_located(
    (By.CLASS_NAME, "complete-header"))).text
print(thank_you)

# ---------- Back home ----------
driver.find_element(By.ID, "back-to-products").click()

driver.quit()
