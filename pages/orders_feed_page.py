from pages.base_page import BasePage
from locators.locators import OrdersFeedPageLocators
from conftest import BASE_URL
import time

class OrdersFeedPage(BasePage):
    """Класс для взаимодействия с лентой заказов"""
    
    def click_order(self):
        """Клик на первый заказ из списка"""
        orders = self.driver.find_elements(*OrdersFeedPageLocators.ORDER_CARD)
        if orders:
            self.driver.execute_script("arguments[0].scrollIntoView(true);", orders[0])
            orders[0].click()
            time.sleep(0.5)
    
    def is_modal_visible(self):
        """Проверка видимости модального окна заказа"""
        return self.is_visible(OrdersFeedPageLocators.MODAL_OVERLAY, 3)
    
    def close_modal(self):
        """Закрытие модального окна"""
        if self.is_visible(OrdersFeedPageLocators.MODAL_OVERLAY, 3):
            self.click_element(OrdersFeedPageLocators.MODAL_CLOSE)
            self.wait_invisible(OrdersFeedPageLocators.MODAL_OVERLAY, 5)
    
    def get_total_orders_count(self):
        """Получить количество выполненных заказов за всё время"""
        try:
            element = self.find_element(OrdersFeedPageLocators.TOTAL_ORDERS_COUNT)
            return int(element.text)
        except:
            return 0
    
    def get_today_orders_count(self):
        """Получить количество выполненных заказов за сегодня"""
        try:
            element = self.find_element(OrdersFeedPageLocators.TODAY_ORDERS_COUNT)
            return int(element.text)
        except:
            return 0
    
    def get_in_progress_orders(self):
        """Получить список заказов в работе"""
        try:
            element = self.find_element(OrdersFeedPageLocators.IN_PROGRESS_SECTION)
            return element.text if element else None
        except:
            return None
    
    def is_feed_page(self):
        """Проверка что мы на странице ленты заказов"""
        return "feed" in self.driver.current_url
    
    def get_current_url(self):
        """Получить текущий URL страницы"""
        return self.driver.current_url
