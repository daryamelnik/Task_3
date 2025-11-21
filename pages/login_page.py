from pages.base_page import BasePage
from locators.locators import LoginPageLocators
from selenium.webdriver.common.by import By

class LoginPage(BasePage):
    def enter_email(self, email):
        self.send_text(LoginPageLocators.EMAIL_INPUT, email)

    def enter_password(self, password):
        self.send_text(LoginPageLocators.PASSWORD_INPUT, password)

    def click_login(self):
        self.click_element(LoginPageLocators.LOGIN_BUTTON)

    def click_login_button(self):
        self.click_element((By.XPATH, "//button[contains(text(), 'Войти в аккаунт')]"))

    def click_recover_password(self):
        self.click_element(LoginPageLocators.RECOVER_PASSWORD_LINK)

    def login(self, email, password):
        self.enter_email(email)
        self.enter_password(password)
        self.click_login()