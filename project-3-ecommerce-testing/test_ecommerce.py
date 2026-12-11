
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC


@pytest.fixture
def driver():
    browser = webdriver.Chrome()
    browser.maximize_window()
    yield browser
    browser.quit()


def login(driver):
    driver.get("https://www.saucedemo.com/")

    wait = WebDriverWait(driver, 10)

    wait.until(
        EC.visibility_of_element_located((By.ID, "user-name"))
    ).send_keys("standard_user")

    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    wait.until(
        EC.visibility_of_element_located((By.CLASS_NAME, "inventory_list"))
    )


def test_valid_login(driver):
    login(driver)

    heading = driver.find_element(By.CLASS_NAME, "title")

    assert heading.text == "Products"
    print("TC01 PASS: Login successful")


def test_product_sorting(driver):
    login(driver)

    dropdown = Select(
        driver.find_element(By.CLASS_NAME, "product_sort_container")
    )
    dropdown.select_by_value("lohi")

    prices = [
        float(price.text.replace("$", ""))
        for price in driver.find_elements(
            By.CLASS_NAME, "inventory_item_price"
        )
    ]

    assert prices == sorted(prices)
    print("TC02 PASS: Products sorted by price")


def test_add_product_to_cart(driver):
    login(driver)

    driver.find_element(
        By.ID, "add-to-cart-sauce-labs-backpack"
    ).click()

    cart_badge = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            (By.CLASS_NAME, "shopping_cart_badge")
        )
    )

    assert cart_badge.text == "1"
    print("TC03 PASS: Product added to cart")


def test_complete_checkout(driver):
    login(driver)

    wait = WebDriverWait(driver, 15)

    driver.find_element(
        By.ID, "add-to-cart-sauce-labs-backpack"
    ).click()

    driver.find_element(
        By.CLASS_NAME, "shopping_cart_link"
    ).click()

    wait.until(
        EC.url_contains("cart.html")
    )

    checkout_button = wait.until(
        EC.element_to_be_clickable((By.ID, "checkout"))
    )
    checkout_button.click()

    wait.until(
        EC.visibility_of_element_located((By.ID, "first-name"))
    ).send_keys("Test")

    driver.find_element(By.ID, "last-name").send_keys("User")
    driver.find_element(By.ID, "postal-code").send_keys("44600")

    driver.find_element(By.ID, "continue").click()

    wait.until(
        EC.url_contains("checkout-step-two.html")
    )

    finish_button = wait.until(
        EC.element_to_be_clickable((By.ID, "finish"))
    )
    finish_button.click()

    confirmation = wait.until(
        EC.visibility_of_element_located(
            (By.CLASS_NAME, "complete-header")
        )
    )

    assert confirmation.text == "Thank you for your order!"
    print("TC04 PASS: Checkout completed successfully")
