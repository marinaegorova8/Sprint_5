from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from data import Urls, ExistingUser, TestData
from helpers import generate_unique_email
import locators


class TestUserRegistration:

    def test_registration_valid_data_success(self, driver):
        unique_email = generate_unique_email()

        WebDriverWait(driver, 5).until(
            EC.element_to_be_clickable(locators.LOGIN_REGISTER_BUTTON)
        ).click()

        WebDriverWait(driver, 5).until(
            EC.element_to_be_clickable(locators.NO_ACCOUNT_BUTTON)
        ).click()

        WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(locators.EMAIL_INPUT)
        ).send_keys(unique_email)
        driver.find_element(*locators.PASSWORD_INPUT).send_keys(TestData.NEW_USER_PASSWORD)
        driver.find_element(*locators.SUBMIT_PASSWORD_INPUT).send_keys(TestData.NEW_USER_PASSWORD)
        driver.find_element(*locators.CREATE_ACCOUNT_BUTTON).click()

        avatar = WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(locators.AVATAR_BUTTON)
        )
        user_name = driver.find_element(*locators.USER_NAME).text

        assert driver.current_url == Urls.REGISTRATION_URL
        assert avatar.is_displayed()
        assert user_name == ExistingUser.NAME

    def test_registration_invalid_email_shows_error(self, driver):
        WebDriverWait(driver, 5).until(
            EC.element_to_be_clickable(locators.LOGIN_REGISTER_BUTTON)
        ).click()

        WebDriverWait(driver, 5).until(
            EC.element_to_be_clickable(locators.NO_ACCOUNT_BUTTON)
        ).click()

        WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(locators.EMAIL_INPUT)
        ).send_keys(TestData.INVALID_EMAIL)
        driver.find_element(*locators.PASSWORD_INPUT).send_keys(TestData.NEW_USER_PASSWORD)
        driver.find_element(*locators.SUBMIT_PASSWORD_INPUT).send_keys(TestData.NEW_USER_PASSWORD)
        driver.find_element(*locators.CREATE_ACCOUNT_BUTTON).click()

        error_message = WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(locators.ERROR_MESSAGE)
        )
        error_fields = driver.find_elements(*locators.ERROR_INPUT_WRAPPERS)

        assert error_message.is_displayed()
        assert error_message.text == "Ошибка"
        assert len(error_fields) == 3

    def test_registration_existing_user_shows_error(self, driver):
        WebDriverWait(driver, 5).until(
            EC.element_to_be_clickable(locators.LOGIN_REGISTER_BUTTON)
        ).click()

        WebDriverWait(driver, 5).until(
            EC.element_to_be_clickable(locators.NO_ACCOUNT_BUTTON)
        ).click()

        WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(locators.EMAIL_INPUT)
        ).send_keys(ExistingUser.EMAIL)
        driver.find_element(*locators.PASSWORD_INPUT).send_keys(ExistingUser.PASSWORD)
        driver.find_element(*locators.SUBMIT_PASSWORD_INPUT).send_keys(ExistingUser.PASSWORD)
        driver.find_element(*locators.CREATE_ACCOUNT_BUTTON).click()

        error_message = WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(locators.ERROR_MESSAGE)
        )
        error_fields = driver.find_elements(*locators.ERROR_INPUT_WRAPPERS)

        assert error_message.is_displayed()
        assert error_message.text == "Ошибка"
        assert len(error_fields) == 3