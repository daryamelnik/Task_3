from pages.base_page import BasePage
from locators.locators import PersonalAccountPageLocators
import time

class PersonalAccountPage(BasePage):
    """Класс для взаимодействия с личным кабинетом"""
    
    def is_on_account_page(self):
        """Проверка, что мы на странице личного кабинета"""
        return self.is_visible(PersonalAccountPageLocators.PROFILE_BUTTON, 5)
    
    def click_order_history(self):
        """Клик на раздел История заказов"""
        self.click_element(PersonalAccountPageLocators.ORDER_HISTORY_BUTTON)
        time.sleep(1)
    
    def click_exit(self):
        """Клик на кнопку Выход"""
        self.click_element(PersonalAccountPageLocators.EXIT_BUTTON)
        time.sleep(1)
    
    def is_order_history_visible(self):
        """Проверка видимости истории заказов"""
        return self.is_visible(PersonalAccountPageLocators.ORDER_ITEM, 5)
