from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://example.com/login")

# Valid login
driver.find_element(By.ID, "username").send_keys("valid_user")
driver.find_element(By.ID, "password").send_keys("correct_pass")
driver.find_element(By.ID, "login-button").click()

# Check result
assert "dashboard" in driver.current_url

# Invalid login
driver.get("https://example.com/login")
driver.find_element(By.ID, "username").send_keys("wrong_user")
driver.find_element(By.ID, "password").send_keys("wrong_pass")
driver.find_element(By.ID, "login-button").click()

assert "error" in driver.page_source
driver.quit()
