from pages.base_page import BasePage
from locators.locators import PasswordRecoveryPageLocators

class PasswordRecoveryPage(BasePage):
    def enter_email(self, email):
        self.send_text(PasswordRecoveryPageLocators.EMAIL_INPUT, email)

    def click_recover(self):
        self.click_element(PasswordRecoveryPageLocators.RECOVER_BUTTON)

    def click_toggle_password(self):
        self.click_element(PasswordRecoveryPageLocators.PASSWORD_EYE_BUTTON)

    def is_recover_page(self):
        # Проверяем что мы на странице восстановления по наличию EMAIL_INPUT
        return self.wait_for_element(PasswordRecoveryPageLocators.EMAIL_INPUT, timeout=5)