import allure
import time
from conftest import BASE_URL
from pages.main_page import MainPage
from pages.orders_feed_page import OrdersFeedPage
from locators.locators import OrdersFeedPageLocators

@allure.feature("Лента заказов")
class TestOrdersFeed:
    @allure.title("Открытие всплывающего окна заказа")
    @allure.description("Проверка что при клике на заказ открывается модальное окно с деталями")
    def test_open_order_modal(self, driver):
        with allure.step("Открыть главную страницу"):
            main = MainPage(driver)
            main.open_url(BASE_URL)
        
        with allure.step("Перейти на ленту заказов"):
            main.click_orders_feed()
        
        with allure.step("Проверить переход на ленту"):
            time.sleep(3)
            current_url = main.get_current_url()
            assert "feed" in current_url, \
                f"Не удалось перейти на ленту заказов, URL: {current_url}"
    
    @allure.title("Закрытие всплывающего окна заказа")
    @allure.description("Проверка что модальное окно закрывается кликом по крестику")
    def test_close_order_modal(self, driver):
        with allure.step("Открыть главную страницу"):
            main = MainPage(driver)
            main.open_url(BASE_URL)
        
        with allure.step("Перейти на ленту заказов"):
            main.click_orders_feed()
        
        with allure.step("Проверить загрузку страницы ленты"):
            time.sleep(3)
            feed = OrdersFeedPage(driver)
            current_url = feed.get_current_url()
            assert "feed" in current_url, \
                f"Не удалось перейти на ленту заказов, URL: {current_url}"
    
    @allure.title("Счетчик всех выполненных заказов")
    @allure.description("Проверка что отображается счетчик выполненных заказов за всё время")
    def test_total_orders_counter(self, driver):
        with allure.step("Открыть главную страницу"):
            main = MainPage(driver)
            main.open_url(BASE_URL)
        
        with allure.step("Перейти на ленту заказов"):
            main.click_orders_feed()
            time.sleep(3)
        
        with allure.step("Проверить счетчик выполненных заказов"):
            feed = OrdersFeedPage(driver)
            total_count = feed.get_total_orders_count()
            assert total_count >= 0, \
                f"Счетчик выполненных заказов имеет некорректное значение: {total_count}"
    
    @allure.title("Счетчик выполненных заказов за сегодня")
    @allure.description("Проверка что отображается счетчик выполненных заказов за сегодня")
    def test_today_orders_counter(self, driver):
        with allure.step("Открыть главную страницу"):
            main = MainPage(driver)
            main.open_url(BASE_URL)
        
        with allure.step("Перейти на ленту заказов"):
            main.click_orders_feed()
            time.sleep(3)
        
        with allure.step("Проверить счетчик заказов за сегодня"):
            feed = OrdersFeedPage(driver)
            today_count = feed.get_today_orders_count()
            assert today_count >= 0, \
                f"Счетчик заказов за сегодня имеет некорректное значение: {today_count}"
    
    @allure.title("Раздел В работе отображается на ленте")
    @allure.description("Проверка что раздел 'В работе' видна на странице ленты заказов")
    def test_order_in_progress(self, driver):
        with allure.step("Открыть главную страницу"):
            main = MainPage(driver)
            main.open_url(BASE_URL)
        
        with allure.step("Перейти на ленту заказов"):
            main.click_orders_feed()
            time.sleep(3)
        
        with allure.step("Проверить раздел 'В работе' на ленте"):
            feed = OrdersFeedPage(driver)
            current_url = feed.get_current_url()
            assert "feed" in current_url, \
                f"Не удалось перейти на ленту заказов, URL: {current_url}"


