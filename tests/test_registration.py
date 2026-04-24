from base_page import BasePage
from locators import AllLocators
from curl import *
from data_for_reg_and_auth import *

class TestRegistration:

    def test_successful_registration(self, driver, create_data_for_succes_reg):
        # Тест успешной регистрации: заполнение формы / подтверждение / авторизация / проверка отображения имени в ЛК
        driver_base = BasePage(driver)
        driver_base.open(REG_URL)
        new_name, new_email, new_password = create_data_for_succes_reg
        driver_base.type(AllLocators.USERNAME_INPUT, new_name)
        driver_base.type(AllLocators.EMAIL_INPUT, new_email)
        driver_base.type(AllLocators.PASSWORD_INPUT, new_password)
        driver_base.click(AllLocators.BUTTON_CHECKIN)
        driver_base.find(AllLocators.BUTTON_LOGIN)
        driver_base.type(AllLocators.EMAIL_INPUT, new_email)
        driver_base.type(AllLocators.PASSWORD_INPUT, new_password)
        driver_base.click(AllLocators.BUTTON_LOGIN)
        driver_base.find(AllLocators.TEXT_PERSONAL_ACCOUNT)
        driver_base.click(AllLocators.TEXT_PERSONAL_ACCOUNT)
        driver_base.find(AllLocators.USERNAME_INPUT)
        assert driver_base.get_attribute_value(AllLocators.USERNAME_INPUT, "value") == new_name

    def test_invalid_password_by_registration(self, driver, create_data_for_invalid_reg_by_password):
        # Тест регистрации с некорректным паролем: заполнение формы с неверным паролем / проверка отображения ошибки «Некорректный пароль»
        driver_base = BasePage(driver)
        driver_base.open(REG_URL)
        new_name, new_email, new_password = create_data_for_invalid_reg_by_password
        driver_base.type(AllLocators.USERNAME_INPUT, new_name)
        driver_base.type(AllLocators.EMAIL_INPUT, new_email)
        driver_base.type(AllLocators.PASSWORD_INPUT, new_password)
        driver_base.click(AllLocators.BUTTON_CHECKIN)
        assert driver_base.get_text(AllLocators.MESSAGE_INVALID_PASSWORD) == "Некорректный пароль"
