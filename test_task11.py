import logging

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
import time


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.get("https://www.saucedemo.com/")
    yield driver
    driver.quit()

@pytest.mark.positive
def test_valid_login(driver):  # Positive Test Case
    logging.info(driver.title)
    driver.find_element(By.ID, "user-name").send_keys("standard_user")   # Enter valid username
    driver.find_element(By.ID, "password").send_keys("secret_sauce")    # Enter valid password
    driver.find_element(By.ID, "login-button").click() # Click on login

    time.sleep(2)

    # Check dashboard URL
    assert "inventory" in driver.current_url

@pytest.mark.negative
def test_invalid_login(driver):  # Negative Test Case
    logging.info(driver.title)
    driver.find_element(By.ID, "user-name").send_keys("wrong_user")
    driver.find_element(By.ID, "password").send_keys("wrong_password")
    driver.find_element(By.ID, "login-button").click()

    time.sleep(2)

    error_message = driver.find_element(By.XPATH, "//h3").text
    assert "Epic sadface" in error_message

@pytest.mark.title
def test_page_title(driver):  # Test Title of Webpage
    title = driver.title
    logging.info(driver.title)
    assert "Swag Labs" in title

@pytest.mark.home
def test_homepage_url(driver):  # Test Homepage URL
    logging.info(driver.current_url)
    url = driver.current_url
    assert url == "https://www.saucedemo.com/"

@pytest.mark.url
def test_dashboard_url(driver):  # Test Dashboard URL
    logging.info(driver.current_url)
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    time.sleep(2)
    assert "inventory" in driver.current_url
