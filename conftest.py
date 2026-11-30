import pytest
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from data import Urls, ExistingUser
import locators


@pytest.fixture
def driver():
    chrome_driver = webdriver.Chrome()
    chrome_driver.maximize_window()
    chrome_driver.get(Urls.BASE_URL)
    yield chrome_driver
    chrome_driver.quit()

@pytest.fixture
def logged_in_driver(driver):
    WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable(locators.LOGIN_REGISTER_BUTTON)
    ).click()

    WebDriverWait(driver, 5).until(
        EC.visibility_of_element_located(locators.EMAIL_INPUT)
    ).send_keys(ExistingUser.EMAIL)

    driver.find_element(*locators.PASSWORD_INPUT).send_keys(ExistingUser.PASSWORD)
    driver.find_element(*locators.LOGIN_BUTTON).click()

    WebDriverWait(driver, 5).until(
        EC.visibility_of_element_located(locators.AVATAR_BUTTON)
    )
    return driver