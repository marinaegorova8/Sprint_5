from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

import locators


class TestUserLogout:

    def test_logout_authorized_user_success(self, logged_in_driver):
        WebDriverWait(logged_in_driver, 5).until(
            EC.element_to_be_clickable(locators.LOGOUT_BUTTON)
        ).click()

        login_register_button = WebDriverWait(logged_in_driver, 5).until(
            EC.visibility_of_element_located(locators.LOGIN_REGISTER_BUTTON)
        )

        assert login_register_button.is_displayed()
        assert len(logged_in_driver.find_elements(*locators.AVATAR_BUTTON)) == 0
        assert len(logged_in_driver.find_elements(*locators.USER_NAME)) == 0