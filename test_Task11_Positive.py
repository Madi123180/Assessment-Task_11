import time   #imported time library to use time.sleep
from selenium import  webdriver #imported webdriver to launch and execute TC in particular browser
from selenium.webdriver.common.by import By
import pytest
from selenium.webdriver.common.keys import Keys


#Question 1: Validating URL after clicking the Login button
def test_positive_url_validation():
    driver = webdriver.Chrome()

    # sending request to launch the url in the specified browser using created variable
    driver.get("https://www.guvi.in/")
    driver.maximize_window()

    # Clicking the login button
    driver.find_element(By.ID, "login-btn").click()
    time.sleep(2)

    #validating whether url appeared correctly or not in the current page
    assert "https://www.guvi.in/sign-in/" in driver.current_url
    driver.quit()

#Question 2: Validating buttons Visibility and Enable
def test_positive_fields_enable_visible():
    #created variable
    driver = webdriver.Chrome()

    #sending request to launch the url in the specified browser using created variable
    driver.get("https://www.guvi.in/")
    driver.maximize_window()

    #Clicking the login button
    driver.find_element(By.ID, "login-btn").click()
    time.sleep(3)

    #finding email id field using ID element and entering the values
    EmailField = driver.find_element(By.ID, "email")
    time.sleep(5)

    # creating variable and validating whether email field is visible
    Emailfieldvisible = EmailField.is_displayed()
    time.sleep(5)

    # Validating email field is enabled
    Emailfieldenable = EmailField.is_enabled()
    time.sleep(5)

    #if both visible and enable working as expected entering value for email field
    if Emailfieldvisible and Emailfieldenable:
        EmailField.send_keys("abc@abc.com")

    # finding password field using ID element and entering the values
    PwdField = driver.find_element(By.ID, "password")
    time.sleep(5)

    # creating variable and validating whether password field is visible
    Pwdfieldvisible = PwdField.is_displayed()
    time.sleep(5)

    # Validating password field is enabled
    Pwdfieldenable = PwdField.is_enabled()
    time.sleep(5)

    # if both visible and enable working as expected entering value for password field
    if Pwdfieldvisible and Pwdfieldenable:
        PwdField.send_keys("abcabc")
    time.sleep(2)

    driver.quit()

# Question 3:  Valid login and validating whether login button is working as expected
def test_positive_valid_login():
    # created variable
    driver = webdriver.Chrome()

    #sending request to launch the url in the specified browser using created variable
    driver.get("https://www.guvi.in/")
    driver.maximize_window()

    #Clicking the login button
    driver.find_element(By.ID, "login-btn").click()
    time.sleep(2)

    #finding Username and Password fields using ID element and entering the values
    search = driver.find_element(By.ID, "email")
    search.send_keys("abc@abc.com")
    time.sleep(2)

    search = driver.find_element(By.ID, "password")
    search.send_keys("abcabc")

    #Clicking the login button and Validating login button is working properly
    driver.find_element(By.CSS_SELECTOR, ".btn.login-btn").click()
    time.sleep(2)
    assert "https://www.guvi.in" in driver.current_url
    driver.quit()



