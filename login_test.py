from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/login")
driver.maximize_window()

wait = WebDriverWait(driver, 10)

# -------- TEST CASE 1: VALID LOGIN --------
print("Running Valid Login Test")

driver.find_element(By.ID, "username").send_keys("tomsmith")
time.sleep(2)

driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")
time.sleep(2)

driver.find_element(By.XPATH, "//button[@type='submit']").click()

time.sleep(3)

success_msg = driver.find_element(By.ID, "flash").text

if "You logged into a secure area!" in success_msg:
    print("Valid Login Test PASSED")
else:
    print("Valid Login Test FAILED")

time.sleep(5)

# Logout
driver.find_element(By.XPATH, "//a[@href='/logout']").click()
time.sleep(3)

# -------- TEST CASE 2: INVALID LOGIN --------
print("Running Invalid Login Test")

driver.find_element(By.ID, "username").send_keys("wronguser")
time.sleep(2)

driver.find_element(By.ID, "password").send_keys("wrongpass")
time.sleep(2)

driver.find_element(By.XPATH, "//button[@type='submit']").click()

time.sleep(3)

error_msg = driver.find_element(By.ID, "flash").text

if "Your username is invalid!" in error_msg:
    print("Invalid Login Test PASSED")
else:
    print("Invalid Login Test FAILED")

time.sleep(10)

driver.quit()