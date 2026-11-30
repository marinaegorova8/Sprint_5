from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from data import Urls, ExistingUser
import locators


class TestUserLogin:

    def test_login_valid_credentials_success(self, driver):
        WebDriverWait(driver, 5).until(
            EC.element_to_be_clickable(locators.LOGIN_REGISTER_BUTTON)
        ).click()

        WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(locators.EMAIL_INPUT)
        ).send_keys(ExistingUser.EMAIL)
        driver.find_element(*locators.PASSWORD_INPUT).send_keys(ExistingUser.PASSWORD)
        driver.find_element(*locators.LOGIN_BUTTON).click()

        avatar = WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(locators.AVATAR_BUTTON)
        )
        user_name = driver.find_element(*locators.USER_NAME).text

        assert driver.current_url == Urls.LOGIN_URL
        assert avatar.is_displayed()
        assert user_name == ExistingUser.NAME