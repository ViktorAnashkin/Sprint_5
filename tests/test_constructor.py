from base_page import BasePage
from locators import AllLocators
from curl import BASE_URL
import pytest

class TestNavigationInConstructor:
    images = [AllLocators.IMAGE_ROLLS_R2D3, AllLocators.IMAGE_SAUCE_ANTARIAN, AllLocators.IMAGE_FILLING_CHEESE_ASTEROID]

    @pytest.mark.parametrize('image', images)
    def test_navigation_in_constructor_by_elements(self, driver, image):
        # Тест проверки отображения изображений ингредиентов в разделах конструктора (булки, соусы, начинки)
        driver_base = BasePage(driver)
        driver_base.open(BASE_URL)
        driver_base.find(AllLocators.TEXT_ASSEMBLE_BURGER)
        element_img = driver_base.element_visible(image)
        assert element_img.is_displayed()

    def test_navigation_in_constructor_by_section_rolls(self, driver):
        # Тест навигации и активации раздела «Булки» в конструкторе бургеров
        driver_base = BasePage(driver)
        driver_base.open(BASE_URL)
        driver_base.find(AllLocators.TEXT_ASSEMBLE_BURGER)
        driver_base.click(AllLocators.TEXT_SECTION_SAUCES)
        driver_base.click(AllLocators.TEXT_SECTION_ROLLS)
        active_element = driver_base.element_visible(AllLocators.SECTION_ROLLS_ACTIVE)
        assert active_element is not None, "Раздел не выбран"

    def test_navigation_in_constructor_by_section_sauces(self, driver):
        # Тест навигации и активации раздела «Соусы» в конструкторе бургеров
        driver_base = BasePage(driver)
        driver_base.open(BASE_URL)
        driver_base.find(AllLocators.TEXT_ASSEMBLE_BURGER)
        driver_base.click(AllLocators.TEXT_SECTION_SAUCES)
        active_element = driver_base.element_visible(AllLocators.SECTION_SAUCES_ACTIVE)
        assert active_element is not None, "Раздел не выбран"

    def test_navigation_in_constructor_by_section_fillings(self, driver):
        # Тест навигации и активации раздела «Начинки» в конструкторе бургеров
        driver_base = BasePage(driver)
        driver_base.open(BASE_URL)
        driver_base.find(AllLocators.TEXT_ASSEMBLE_BURGER)
        driver_base.click(AllLocators.TEXT_SECTION_FILLINGS)
        active_element = driver_base.element_visible(AllLocators.SECTION_FILLINGS_ACTIVE)
        assert active_element is not None, "Раздел не выбран"
