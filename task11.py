from selenium import webdriver
from selenium.webdriver.common.by import By
import time


def login_and_fetch_data():
    # Start browser
    driver = webdriver.Chrome()

    # Open website
    driver.get("https://www.saucedemo.com/")

    time.sleep(2)

    # Fetch title
    title = driver.title
    print("Title of webpage:", title)

    # Fetch current URL
    current_url = driver.current_url
    print("Current URL:", current_url)

    # Enter username
    username = driver.find_element(By.ID, "user-name")
    username.send_keys("standard_user")

    # Enter password
    password = driver.find_element(By.ID, "password")
    password.send_keys("secret_sauce")

    # Click login
    login_button = driver.find_element(By.ID, "login-button")
    login_button.click()

    time.sleep(3)

    # Get dashboard URL
    dashboard_url = driver.current_url
    print("Dashboard URL:", dashboard_url)

    # Extract entire page source
    page_content = driver.page_source

    # Save content to text file
    with open("webpage_task_11.txt", "w", encoding="utf-8") as file:
        file.write(page_content)

    print("Webpage content saved successfully!")

    driver.quit()


# Run function
if __name__ == "__main__":
    login_and_fetch_data()