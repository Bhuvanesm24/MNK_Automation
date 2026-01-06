from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Launch browser
driver = webdriver.Chrome()
driver.get("https://www.saucedemo.com/")

wait = WebDriverWait(driver, 10)

# Enter username
wait.until(EC.visibility_of_element_located((By.ID, "user-name"))).send_keys("standard_user")

# Enter password
driver.find_element(By.ID, "password").send_keys("secret_sauce")

# Click login button
driver.find_element(By.ID, "login-button").click()

# Optional: verify login success
wait.until(EC.presence_of_element_located((By.CLASS_NAME, "inventory_list")))
print("Login successful")

# driver.quit()
