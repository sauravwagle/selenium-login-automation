
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


driver = webdriver.Chrome()

try:
    # Open the practice login page
    driver.get("https://the-internet.herokuapp.com/login")

    # Enter username
    driver.find_element(By.ID, "username").send_keys("tomsmith")

    # Enter password
    driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")

    # Click Login
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

    # Check login result
    message = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "flash"))
    )

    if "You logged into a secure area!" in message.text:
        print("TC01 PASS: Valid login successful")
    else:
        print("TC01 FAIL: Unexpected login message")

finally:
    driver.quit()
