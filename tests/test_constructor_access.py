from base_page import BasePage
from locators import AllLocators
from curl import BASE_URL

class TestTransferFromPersonalAccountToConstructor:

    def test_transfer_from_personal_account_to_constructor_by_text_constructor(self, driver):
        # Тест перехода в конструктор через текст «Конструктор»
        driver_base = BasePage(driver)
        driver_base.open(BASE_URL)
        driver_base.find(AllLocators.TEXT_PERSONAL_ACCOUNT)
        driver_base.click(AllLocators.TEXT_PERSONAL_ACCOUNT)
        driver_base.find(AllLocators.TEXT_CONSTRUCTOR)
        driver_base.click(AllLocators.TEXT_CONSTRUCTOR)
        driver_base.find(AllLocators.TEXT_ASSEMBLE_BURGER)
        assert driver_base.get_text(AllLocators.TEXT_ASSEMBLE_BURGER) == 'Соберите бургер'

    def test_transfer_from_personal_account_to_constructor_by_logotip(self, driver):
        # Тест перехода в конструктор через логотип
        driver_base = BasePage(driver)
        driver_base.open(BASE_URL)
        driver_base.find(AllLocators.TEXT_PERSONAL_ACCOUNT)
        driver_base.click(AllLocators.TEXT_PERSONAL_ACCOUNT)
        driver_base.find(AllLocators.LOGOTIP)
        driver_base.click(AllLocators.LOGOTIP)
        driver_base.find(AllLocators.TEXT_ASSEMBLE_BURGER)
        assert driver_base.get_text(AllLocators.TEXT_ASSEMBLE_BURGER) == 'Соберите бургер'
