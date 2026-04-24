import pytest
from selenium import webdriver
import random

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()

@pytest.fixture
def create_data_for_succes_reg():
    new_name = f'Viktor{random.randint(100, 999)}'
    new_email = f'viktor_anashkin_43_123{random.randint(100, 999)}@yandex.ru'
    new_password = f's{random.randint(100000, 999999)}v'
    return new_name, new_email, new_password

@pytest.fixture
def create_data_for_invalid_reg_by_password():
    new_name = f'Viktor{random.randint(100, 999)}'
    new_email = f'viktor_anashkin_43_123{random.randint(100, 999)}@yandex.ru'
    new_password = f's{random.randint(100, 999)}v'
    return new_name, new_email, new_password
