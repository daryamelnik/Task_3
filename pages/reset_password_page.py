from pages.base_page import BasePage
from locators.locators import ResetPasswordPageLocators

class ResetPasswordPage(BasePage):
    def enter_code(self, code):
        self.send_text(ResetPasswordPageLocators.CODE_INPUT, code)

    def enter_new_password(self, password):
        self.send_text(ResetPasswordPageLocators.NEW_PASSWORD_INPUT, password)

    def click_save(self):
        self.click_element(ResetPasswordPageLocators.SAVE_BUTTON)

    def is_reset_password_page(self):
        # Проверяем что мы на странице сброса пароля по наличию NEW_PASSWORD_INPUT
        return self.wait_for_element(ResetPasswordPageLocators.NEW_PASSWORD_INPUT, timeout=5)
