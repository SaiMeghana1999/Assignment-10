from selenium import webdriver
from selenium.webdriver.common.by import By
import time


def login_and_fetch_data():
    driver = webdriver.Chrome() # Start browser
    driver.get("https://www.saucedemo.com/") # Open website
    time.sleep(2)
    title = driver.title    # Fetch title details
    print("Title of webpage:", title)
    current_url = driver.current_url  # Fetch current URL
    print("Current URL:", current_url)
    username = driver.find_element(By.ID, "user-name")  # Enter username
    username.send_keys("standard_user")
    password = driver.find_element(By.ID, "password")  # Enter password
    password.send_keys("secret_sauce")
    login_button = driver.find_element(By.ID, "login-button")  # Click login
    login_button.click()
    time.sleep(3)

    dashboard_url = driver.current_url   # Get dashboard URL
    print("Dashboard URL:", dashboard_url)
    page_content = driver.page_source  #  entire page details

    with open("webpage_task_11.txt", "w", encoding="utf-8") as file:
        file.write(page_content)       # Save content to text file
    print("Webpage content saved successfully!")

    driver.quit()


# Run function
if __name__ == "__main__":
    login_and_fetch_data()