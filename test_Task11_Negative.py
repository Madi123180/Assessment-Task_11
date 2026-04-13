import time   #imported time library to use time.sleep
from calendar import error
from pickle import BYTEARRAY8

from selenium import  webdriver #imported webdriver to launch and execute TC in particular browser
from selenium.webdriver.common.by import By
import pytest
from selenium.webdriver.common.keys import Keys


#Question 1: Clicking login button and entered incorrect url, to validate failed status
def test_negative_url_validation():
    driver = webdriver.Chrome()

    # sending request to launch the url in the specified browser using created variable
    driver.get("https://www.guvi.in/")
    driver.maximize_window()

    # Clicking the login button
    driver.find_element(By.ID, "login-btn").click()
    time.sleep(2)

    #Entered incorrect url and doing assertion here
    assert "https://www.guvi.in/register/?sourceUri=http%3A%2F%2Fwww.guvi.in%2F" in driver.current_url

    driver.quit()

#Question 2: Entered incorrect element name for both fields, and Visibility & enablement are failed
def test_negative_fields_enable_visible():
    #created variable
    driver = webdriver.Chrome()

    #sending request to launch the url in the specified browser using created variable
    driver.get("https://www.guvi.in/")
    driver.maximize_window()

    #Clicking the login button
    driver.find_element(By.ID, "login-btn").click()
    time.sleep(3)

    #finding email id field using incorrect element
    EmailField = driver.find_element(By.ID, "emails")
    time.sleep(3)

    # creating variable and validating whether email field is visible
    Emailfieldvisible = EmailField.is_displayed()
    time.sleep(3)

    # Validating email field is enabled
    Emailfieldenable = EmailField.is_enabled()
    time.sleep(3)

    #if both visible and enable working as expected entering value for email field
    if Emailfieldvisible and Emailfieldenable:
        EmailField.send_keys("abc@abc.com")

    # finding password field using incorrect element
    PwdField = driver.find_element(By.ID, "passwords")
    time.sleep(3)

    # creating variable and validating whether password field is visible
    Pwdfieldvisible = PwdField.is_displayed()
    time.sleep(3)

    # Validating password field is enabled
    Pwdfieldenable = PwdField.is_enabled()
    time.sleep(3)

    # if both visible and enable working as expected entering value for password field
    if Pwdfieldvisible and Pwdfieldenable:
        PwdField.send_keys("abcabc")

    driver.quit()

# Question 3:  Trying to enter invalid credentials and validating the login button's functionality
def test_negative_invalid_login():
    # created variable
    driver = webdriver.Chrome()

    #sending request to launch the url in the specified browser using created variable
    driver.get("https://www.guvi.in/")
    driver.maximize_window()

    #Clicking the login button
    driver.find_element(By.ID, "login-btn").click()
    time.sleep(2)

    #finding email id field and entering incorrect email id
    search = driver.find_element(By.ID, "email")
    search.send_keys("abc@abc.com")
    time.sleep(2)

    # finding password field and entering incorrect password
    search = driver.find_element(By.ID, "password")
    search.send_keys("abcabc")

    #Clicking the login button and Validating login button is working properly
    driver.find_element(By.CSS_SELECTOR, ".btn.login-btn").click()
    time.sleep(2)

    #validating error for incorrect credentials
    error = driver.find_element(By.CLASS_NAME, "invalid-feedback").text
    assert "Incorrect Email or Password" in error

    #going back and clicking on Login button again
    driver.back()
    driver.find_element(By.ID, "login-btn").click()
    time.sleep(2)

    #Again entering incorrect value for email field
    search = driver.find_element(By.ID, "email")
    search.send_keys("test")
    time.sleep(2)

    search = driver.find_element(By.ID, "password")
    search.send_keys("abcabc")

    #clicking on login button and validating the error message again
    driver.find_element(By.CSS_SELECTOR, ".btn.login-btn").click()
    time.sleep(2)

    error1 = driver.find_element(By.CLASS_NAME, "invalid-feedback").text
    assert "Incorrect Email or Password" in error1

    driver.quit()



