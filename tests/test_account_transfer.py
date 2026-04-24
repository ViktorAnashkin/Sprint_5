from base_page import BasePage
from locators import AllLocators
from curl import BASE_URL

class TestTransferPersonalAccount:

    def test_transfer_to_personal_account(self, driver):
        # Тест перехода в личный кабинет
        driver_base = BasePage(driver)
        driver_base.open(BASE_URL)
        driver_base.find(AllLocators.TEXT_PERSONAL_ACCOUNT)
        driver_base.click(AllLocators.TEXT_PERSONAL_ACCOUNT)
        driver_base.find(AllLocators.BUTTON_LOGIN)
        assert driver_base.get_text(AllLocators.BUTTON_LOGIN) == 'Войти'
