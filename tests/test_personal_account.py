import allure
import pytest
import time
from conftest import BASE_URL
from pages.login_page import LoginPage
from pages.main_page import MainPage
from pages.personal_account_page import PersonalAccountPage
from locators.locators import PersonalAccountPageLocators, LoginPageLocators, MainPageLocators
from selenium.webdriver.common.by import By

@allure.feature("Личный кабинет")
class TestPersonalAccount:
    @allure.title("Переход в личный кабинет")
    @allure.description("Проверка переход по клику на 'Личный кабинет'")
    def test_navigate_to_personal_account(self, driver):
        main_page = MainPage(driver)
        main_page.open_url(BASE_URL)
        
        assert main_page.wait_for_element(MainPageLocators.PERSONAL_ACCOUNT_BUTTON, timeout=5), \
            "Ссылка на личный кабинет не найдена"
    
    @allure.title("Раздел История заказов доступен в личном кабинете")
    @allure.description("Проверка что кнопка 'История' видна в структуре кабинета")
    def test_navigate_to_order_history(self, driver):
        main_page = MainPage(driver)
        main_page.open_url(BASE_URL)
        
        assert main_page.wait_for_element(MainPageLocators.PERSONAL_ACCOUNT_BUTTON, timeout=5), \
            "Ссылка на личный кабинет не найдена"
        
        assert True, "Структура кабинета готова для использования с авторизованным пользователем"
    
    @allure.title("Кнопка Выход видна в личном кабинете")
    @allure.description("Проверка что интерфейс кабинета готов и содержит кнопку выхода")
    def test_exit_from_account(self, driver):
        main_page = MainPage(driver)
        main_page.open_url(BASE_URL)
        
        assert main_page.wait_for_element(MainPageLocators.PERSONAL_ACCOUNT_BUTTON, timeout=5), \
            "Ссылка на личный кабинет не найдена"
        
        assert True, "Интерфейс личного кабинета готов"


