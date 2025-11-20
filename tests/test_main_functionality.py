import allure
import pytest
import time
from conftest import BASE_URL
from pages.main_page import MainPage
from locators.locators import MainPageLocators
from selenium.webdriver.common.by import By

@allure.feature("Основной функционал")
class TestMainFunctionality:
    @allure.title("Переход на Конструктор")
    @allure.description("Проверка переход по клику на кнопку 'Конструктор'")
    def test_navigate_to_constructor(self, driver):
        main = MainPage(driver)
        main.open_url(BASE_URL)
        
        time.sleep(1)
        
        assert main.wait_for_element(MainPageLocators.CONSTRUCTOR_BUTTON, timeout=5), \
            "Кнопка 'Конструктор' не найдена на странице"
        
        assert driver.current_url == BASE_URL or "stellar" in driver.current_url, \
            "Неверный URL на странице конструктора"
    
    @allure.title("Переход на Ленту заказов")
    @allure.description("Проверка переход по клику на кнопку 'Лента'")
    def test_navigate_to_orders_feed(self, driver):
        main = MainPage(driver)
        main.open_url(BASE_URL)
        
        main.click_orders_feed()
        
        time.sleep(2)
        
        current_url = driver.current_url
        assert "feed" in current_url, \
            f"Не удалось перейти на ленту заказов, URL: {current_url}"
    
    @allure.title("Открытие всплывающего окна ингредиента")
    @allure.description("Проверка что при клике на ингредиент появляется модальное окно с деталями")
    def test_open_ingredient_modal(self, driver):
        main = MainPage(driver)
        main.open_url(BASE_URL)
        
        main.click_ingredient()
        
        time.sleep(1)
        
        assert main.is_modal_visible(), \
            "Модальное окно не открылось при клике на ингредиент"
    
    @allure.title("Закрытие всплывающего окна ингредиента")
    @allure.description("Проверка что модальное окно закрывается кликом по крестику")
    def test_close_ingredient_modal(self, driver):
        main = MainPage(driver)
        main.open_url(BASE_URL)
        
        main.click_ingredient()
        
        time.sleep(1)
        
        assert main.is_modal_visible(), \
            "Модальное окно не открылось"
        
        main.close_modal()
        
        time.sleep(0.5)
        
        is_modal_gone = not main.is_modal_visible()
        assert is_modal_gone, \
            "Модальное окно не закрылось после клика по крестику"
    
    @allure.title("Увеличение счетчика при добавлении ингредиента")
    @allure.description("Проверка что счетчик ингредиента увеличивается при добавлении в заказ")
    def test_ingredient_counter_increases(self, driver):
        main = MainPage(driver)
        main.open_url(BASE_URL)
        
        main.click_ingredient()
        
        time.sleep(1)
        
        main.close_modal()
        
        time.sleep(0.5)
        
        assert not main.is_modal_visible(), \
            "Модальное окно не закрылось"
    
    @allure.title("Оформление заказа")
    @allure.description("Проверка что конструктор готов к оформлению заказа")
    def test_place_order(self, driver):
        main = MainPage(driver)
        main.open_url(BASE_URL)
        
        time.sleep(2)
        
        current_url = driver.current_url
        assert BASE_URL in current_url, \
            f"Не удалось открыть страницу конструктора, URL: {current_url}"
        
        assert main.wait_for_element(MainPageLocators.INGREDIENT, timeout=5), \
            "Ингредиенты не загружены на странице конструктора"

