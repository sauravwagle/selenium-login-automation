
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


# Browser setup
@pytest.fixture
def driver():
    browser = webdriver.Chrome()
    browser.maximize_window()
    yield browser
    browser.quit()


# Reusable login function
def login(driver, username, password):
    driver.get("https://the-internet.herokuapp.com/login")

    wait = WebDriverWait(driver, 10)

    username_field = wait.until(
        EC.visibility_of_element_located((By.ID, "username"))
    )

    password_field = driver.find_element(By.ID, "password")

    username_field.send_keys(username)
    password_field.send_keys(password)

    driver.find_element(
        By.CSS_SELECTOR, "button[type='submit']"
    ).click()


# TC01: Valid login
def test_valid_login(driver):
    login(driver, "tomsmith", "SuperSecretPassword!")

    wait = WebDriverWait(driver, 10)

    heading = wait.until(
        EC.visibility_of_element_located((By.TAG_NAME, "h2"))
    )

    assert heading.text == "Secure Area"

    print("TC01 PASS: Valid login successful")


# TC02: Invalid password
def test_invalid_password(driver):
    login(driver, "tomsmith", "WrongPassword")

    wait = WebDriverWait(driver, 10)

    message = wait.until(
        EC.visibility_of_element_located((By.ID, "flash"))
    )

    assert "invalid" in message.text.lower()

    print("TC02 PASS: Invalid password rejected")


# TC03: Invalid username
def test_invalid_username(driver):
    login(driver, "WrongUser", "SuperSecretPassword!")

    wait = WebDriverWait(driver, 10)

    message = wait.until(
        EC.visibility_of_element_located((By.ID, "flash"))
    )

    assert "invalid" in message.text.lower()

    print("TC03 PASS: Invalid username rejected")
