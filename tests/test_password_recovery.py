import allure
import pytest
import time
from conftest import BASE_URL
from pages.login_page import LoginPage
from pages.password_recovery_page import PasswordRecoveryPage
from pages.reset_password_page import ResetPasswordPage
from locators.locators import LoginPageLocators, PasswordRecoveryPageLocators, ResetPasswordPageLocators
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By

@allure.feature("Восстановление пароля")
class TestPasswordRecovery:
    @allure.title("Переход на страницу восстановления пароля")
    @allure.description("Проверка переход на страницу восстановления пароля по кнопке 'Восстановить пароль'")
    def test_navigate_to_recovery_page(self, driver):
        login_page = LoginPage(driver)
        login_page.open_url(BASE_URL)
        
        login_page.click_element((By.XPATH, "//button[contains(text(), 'Войти в аккаунт')]"))
        
        assert login_page.wait_for_element(LoginPageLocators.RECOVER_PASSWORD_LINK, timeout=10), \
            "Ссылка восстановления пароля не найдена на странице логина"
        
        login_page.click_element(LoginPageLocators.RECOVER_PASSWORD_LINK)
        
        recovery_page = PasswordRecoveryPage(driver)
        assert recovery_page.is_recover_page(), \
            "Не удалось перейти на страницу восстановления пароля"
    
    @allure.title("Ввод почты и клик на восстановление")
    @allure.description("Проверка ввода email и клика по кнопке 'Восстановить'")
    def test_recover_password_by_email(self, driver):
        login_page = LoginPage(driver)
        login_page.open_url(BASE_URL)
        
        login_page.click_element((By.XPATH, "//button[contains(text(), 'Войти в аккаунт')]"))
        
        if login_page.wait_for_element(LoginPageLocators.RECOVER_PASSWORD_LINK, timeout=10):
            login_page.click_element(LoginPageLocators.RECOVER_PASSWORD_LINK)
        
        recovery_page = PasswordRecoveryPage(driver)
        
        assert recovery_page.wait_for_element(PasswordRecoveryPageLocators.EMAIL_INPUT, timeout=10), \
            "Поле email не найдено на странице восстановления"
        
        recovery_page.enter_email("test@example.com")
        
        assert recovery_page.wait_for_element(PasswordRecoveryPageLocators.RECOVER_BUTTON, timeout=10), \
            "Кнопка восстановления не найдена"
        
        recovery_page.click_recover()
        
        time.sleep(2)
        
        current_url = driver.current_url
        assert "reset-password" in current_url or recovery_page.wait_for_element(
            ResetPasswordPageLocators.NEW_PASSWORD_INPUT, timeout=5
        ), "Не удалось перейти на страницу сброса пароля после восстановления"
    
    @allure.title("Страница сброса пароля - ввод кода и пароля")
    @allure.description("Проверка ввода кода восстановления и нового пароля на странице сброса")
    def test_reset_password_page_fields(self, driver):
        login_page = LoginPage(driver)
        login_page.open_url(BASE_URL)
        
        login_page.click_element((By.XPATH, "//button[contains(text(), 'Войти в аккаунт')]"))
        
        if login_page.wait_for_element(LoginPageLocators.RECOVER_PASSWORD_LINK, timeout=10):
            login_page.click_element(LoginPageLocators.RECOVER_PASSWORD_LINK)
        
        recovery_page = PasswordRecoveryPage(driver)
        
        if recovery_page.wait_for_element(PasswordRecoveryPageLocators.EMAIL_INPUT, timeout=10):
            recovery_page.enter_email("test@example.com")
        
        if recovery_page.wait_for_element(PasswordRecoveryPageLocators.RECOVER_BUTTON, timeout=10):
            recovery_page.click_recover()
            time.sleep(2)
        
        reset_page = ResetPasswordPage(driver)
        assert reset_page.is_reset_password_page(), \
            "Не удалось перейти на страницу сброса пароля"
        
        assert reset_page.wait_for_element(ResetPasswordPageLocators.NEW_PASSWORD_INPUT, timeout=10), \
            "Поле нового пароля не найдено на странице сброса"
        
        reset_page.enter_code("123456")
        
        reset_page.enter_new_password("NewPassword123!")
        
        assert reset_page.wait_for_element(ResetPasswordPageLocators.SAVE_BUTTON, timeout=5), \
            "Кнопка сохранения не найдена"

