from pages.base_page import BasePage
from locators.locators import MainPageLocators, PersonalAccountPageLocators
from conftest import BASE_URL
import time

class MainPage(BasePage):
    """Класс для взаимодействия с главной страницей (конструктор)"""
    
    def click_constructor(self):
        """Клик на кнопку Конструктор"""
        self.click_element(MainPageLocators.CONSTRUCTOR_BUTTON)
    
    def click_orders_feed(self):
        """Клик на кнопку Лента заказов"""
        self.click_element(MainPageLocators.ORDERS_FEED_BUTTON)
    
    def click_personal_account(self):
        """Клик на личный кабинет"""
        self.click_element(MainPageLocators.PERSONAL_ACCOUNT_BUTTON)
    
    def click_ingredient(self):
        """Клик на первый ингредиент из списка"""
        ingredients = self.driver.find_elements(*MainPageLocators.INGREDIENT)
        if ingredients:
            self.driver.execute_script("arguments[0].scrollIntoView(true);", ingredients[0])
            ingredients[0].click()
            time.sleep(0.5)
    
    def is_modal_visible(self):
        """Проверка видимости модального окна"""
        return self.is_visible(MainPageLocators.MODAL_OVERLAY, 3)
    
    def close_modal(self):
        """Закрытие модального окна по крестику"""
        if self.is_visible(MainPageLocators.MODAL_OVERLAY, 3):
            self.click_element(MainPageLocators.MODAL_CLOSE)
            self.wait_invisible(MainPageLocators.MODAL_OVERLAY, 5)
    
    def get_ingredient_details_visible(self):
        """Проверка, что деталями ингредиента видны в модальном окне"""
        return self.is_visible(MainPageLocators.INGREDIENT_DETAILS, 3)
    
    def click_order_button(self):
        """Клик на кнопку Оформить заказ"""
        self.click_element(MainPageLocators.ORDER_BUTTON)
    
    def get_order_number(self):
        """Получить номер заказа из успешного оформления"""
        element = self.find_element(MainPageLocators.ORDER_NUMBER)
        return element.text if element else None
    
    def is_main_page(self):
        """Проверка что мы на главной странице"""
        return self.driver.current_url == BASE_URL or "stellar" in self.driver.current_url
    
    def get_current_url(self):
        """Получить текущий URL страницы"""
        return self.driver.current_url
    
    def add_ingredient_to_order(self):
        """Добавить ингредиент в заказ"""
        self.click_ingredient()
        time.sleep(1)
