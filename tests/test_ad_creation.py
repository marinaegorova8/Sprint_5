from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from data import Urls, AdData
from helpers import generate_unique_ad_title
import locators


class TestAdCreation:

    def test_create_ad_unauthorized_user_shows_modal(self, driver):
        WebDriverWait(driver, 5).until(
            EC.element_to_be_clickable(locators.POST_AD_BUTTON)
        ).click()

        modal_title = WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located(locators.AUTH_REQUIRED_TITLE)
        )

        assert modal_title.is_displayed()
        assert modal_title.text == "Чтобы разместить объявление, авторизуйтесь"

    def test_create_ad_authorized_user_success(self, logged_in_driver):
        unique_title = generate_unique_ad_title(AdData.TITLE)

        WebDriverWait(logged_in_driver, 5).until(
            EC.element_to_be_clickable(locators.POST_AD_BUTTON)
        ).click()

        WebDriverWait(logged_in_driver, 5).until(
            EC.visibility_of_element_located(locators.AD_TITLE_INPUT)
        ).send_keys(unique_title)

        logged_in_driver.find_element(*locators.CATEGORY_DROPDOWN_BUTTON).click()
        WebDriverWait(logged_in_driver, 5).until(
            EC.element_to_be_clickable(locators.CATEGORY_TECH_OPTION)
        ).click()

        logged_in_driver.find_element(*locators.CONDITION_NEW_RADIO).click()

        logged_in_driver.find_element(*locators.CITY_DROPDOWN_BUTTON).click()
        WebDriverWait(logged_in_driver, 5).until(
            EC.element_to_be_clickable(locators.CITY_NOVOSIBIRSK_OPTION)
        ).click()

        logged_in_driver.find_element(*locators.AD_DESCRIPTION_TEXTAREA).send_keys(AdData.DESCRIPTION)
        logged_in_driver.find_element(*locators.AD_PRICE_INPUT).send_keys(AdData.PRICE)

        publish_button = logged_in_driver.find_element(*locators.PUBLISH_AD_BUTTON)
        logged_in_driver.execute_script("arguments[0].scrollIntoView();", publish_button)
        WebDriverWait(logged_in_driver, 5).until(
            EC.element_to_be_clickable(locators.PUBLISH_AD_BUTTON)
        ).click()

        WebDriverWait(logged_in_driver, 5).until(
            EC.url_to_be(Urls.BASE_URL)
        )

        WebDriverWait(logged_in_driver, 5).until(
            EC.element_to_be_clickable(locators.AVATAR_BUTTON)
        ).click()

        WebDriverWait(logged_in_driver, 5).until(
            EC.visibility_of_element_located(locators.PROFILE_AD_CARDS)
        )
        ad_titles = [el.text for el in logged_in_driver.find_elements(*locators.PROFILE_AD_TITLE)]

        assert unique_title in ad_titles