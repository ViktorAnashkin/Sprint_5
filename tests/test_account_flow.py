from base_page import BasePage
from locators import AllLocators
from curl import BASE_URL
from data_for_reg_and_auth import *

class TestEnterFromAccount:

    def test_enter_by_button_enter_in_account(self, driver):
        # Тест авторизации через кнопку «Войти в аккаунт» на главной странице
        driver_base = BasePage(driver)
        driver_base.open(BASE_URL)
        driver_base.click(AllLocators.BUTTON_LOGIN_ACCOUNT)
        driver_base.type(AllLocators.EMAIL_INPUT, reg_email)
        driver_base.type(AllLocators.PASSWORD_INPUT, reg_password)
        driver_base.click(AllLocators.BUTTON_LOGIN)
        driver_base.find(AllLocators.TEXT_PERSONAL_ACCOUNT)
        driver_base.click(AllLocators.TEXT_PERSONAL_ACCOUNT)
        driver_base.find(AllLocators.USERNAME_INPUT)
        assert driver_base.get_attribute_value(AllLocators.USERNAME_INPUT, "value") == reg_name

    def test_enter_by_button_in_personal_account(self, driver):
        # Тест авторизации через раздел «Личный кабинет» (переход в ЛК / затем авторизация)
        driver_base = BasePage(driver)
        driver_base.open(BASE_URL)
        driver_base.click(AllLocators.TEXT_PERSONAL_ACCOUNT)
        driver_base.find(AllLocators.BUTTON_LOGIN)
        driver_base.type(AllLocators.EMAIL_INPUT, reg_email)
        driver_base.type(AllLocators.PASSWORD_INPUT, reg_password)
        driver_base.click(AllLocators.BUTTON_LOGIN)
        driver_base.find(AllLocators.TEXT_PERSONAL_ACCOUNT)
        driver_base.click(AllLocators.TEXT_PERSONAL_ACCOUNT)
        driver_base.find(AllLocators.USERNAME_INPUT)
        assert driver_base.get_attribute_value(AllLocators.USERNAME_INPUT, "value") == reg_name

    def test_enter_by_button_in_registration_form(self, driver):
        # Тест авторизации через форму регистрации (переход: регистрация / вход / авторизация)
        driver_base = BasePage(driver)
        driver_base.open(BASE_URL)
        driver_base.find(AllLocators.TEXT_PERSONAL_ACCOUNT)
        driver_base.click(AllLocators.TEXT_PERSONAL_ACCOUNT)
        driver_base.find(AllLocators.TEXT_CHECKIN)
        driver_base.click(AllLocators.TEXT_CHECKIN)
        driver_base.find(AllLocators.TEXT_LOGIN)
        driver_base.click(AllLocators.TEXT_LOGIN)
        driver_base.find(AllLocators.BUTTON_LOGIN)
        driver_base.type(AllLocators.EMAIL_INPUT, reg_email)
        driver_base.type(AllLocators.PASSWORD_INPUT, reg_password)
        driver_base.click(AllLocators.BUTTON_LOGIN)
        driver_base.find(AllLocators.TEXT_PERSONAL_ACCOUNT)
        driver_base.click(AllLocators.TEXT_PERSONAL_ACCOUNT)
        driver_base.find(AllLocators.USERNAME_INPUT)
        assert driver_base.get_attribute_value(AllLocators.USERNAME_INPUT, "value") == reg_name

    def test_enter_by_button_of_recovery_password(self, driver):
        # Тест авторизации после перехода через «Восстановить пароль» (восстановление / вход / авторизация)
        driver_base = BasePage(driver)
        driver_base.open(BASE_URL)
        driver_base.find(AllLocators.TEXT_PERSONAL_ACCOUNT)
        driver_base.click(AllLocators.TEXT_PERSONAL_ACCOUNT)
        driver_base.find(AllLocators.TEXT_RECOVERY_PASSWORD)
        driver_base.click(AllLocators.TEXT_RECOVERY_PASSWORD)
        driver_base.find(AllLocators.TEXT_LOGIN)
        driver_base.click(AllLocators.TEXT_LOGIN)
        driver_base.find(AllLocators.BUTTON_LOGIN)
        driver_base.type(AllLocators.EMAIL_INPUT, reg_email)
        driver_base.type(AllLocators.PASSWORD_INPUT, reg_password)
        driver_base.click(AllLocators.BUTTON_LOGIN)
        driver_base.find(AllLocators.TEXT_PERSONAL_ACCOUNT)
        driver_base.click(AllLocators.TEXT_PERSONAL_ACCOUNT)
        driver_base.find(AllLocators.USERNAME_INPUT)
        assert driver_base.get_attribute_value(AllLocators.USERNAME_INPUT, "value") == reg_name


class TestExitFromAccount:

    def test_exit_from_account(self, driver):
        # Тест выхода из аккаунта: авторизация / переход в личный кабинет / выход / проверка очистки поля email
        driver_base = BasePage(driver)
        driver_base.open(BASE_URL)
        driver_base.click(AllLocators.BUTTON_LOGIN_ACCOUNT)
        driver_base.type(AllLocators.EMAIL_INPUT, reg_email)
        driver_base.type(AllLocators.PASSWORD_INPUT, reg_password)
        driver_base.click(AllLocators.BUTTON_LOGIN)
        driver_base.find(AllLocators.TEXT_PERSONAL_ACCOUNT)
        driver_base.click(AllLocators.TEXT_PERSONAL_ACCOUNT)
        driver_base.find(AllLocators.USERNAME_INPUT)
        driver_base.click(AllLocators.BUTTON_LOGOUT)
        assert driver_base.get_attribute_value(AllLocators.EMAIL_INPUT, "value") == ""
