from selenium.webdriver.common.by import By

class LoginPageLocators:
    """Локаторы для страницы входа"""
    EMAIL_INPUT = (By.XPATH, "//input[@name='name' and @type='text']")
    PASSWORD_INPUT = (By.XPATH, "//input[@name='Пароль' and @type='password']")
    LOGIN_BUTTON = (By.XPATH, "//button[contains(text(), 'Войти')]")
    RECOVER_PASSWORD_LINK = (By.XPATH, "//a[contains(text(), 'Восстановить пароль')]")

class PasswordRecoveryPageLocators:
    """Локаторы для страницы восстановления пароля"""
    EMAIL_INPUT = (By.XPATH, "//input[@name='name' and @type='text']")
    RECOVER_BUTTON = (By.XPATH, "//button[contains(text(), 'Восстановить')]")
    BACK_TO_LOGIN_LINK = (By.XPATH, "//a[contains(text(), 'Вернуться')]")

class ResetPasswordPageLocators:
    """Локаторы для страницы сброса пароля"""
    CODE_INPUT = (By.XPATH, "//input[@name='name' and @type='text']")
    NEW_PASSWORD_INPUT = (By.XPATH, "//input[@name='Введите новый пароль' and @type='password']")
    SAVE_BUTTON = (By.XPATH, "//button[contains(text(), 'Сохранить')]")
    LOGIN_LINK = (By.XPATH, "//a[contains(text(), 'Войти')]")

class MainPageLocators:
    """Локаторы для главной страницы (конструктор)"""
    CONSTRUCTOR_BUTTON = (By.CSS_SELECTOR, "a[class*='header__link']")  # Первая ссылка
    ORDERS_FEED_BUTTON = (By.CSS_SELECTOR, "a[class*='header__link'][href*='/feed']")
    PERSONAL_ACCOUNT_BUTTON = (By.CSS_SELECTOR, "a[class*='header__link'][href*='/account']")
    INGREDIENT = (By.CSS_SELECTOR, "a[class*='BurgerIngredient']")
    INGREDIENT_DETAILS = (By.XPATH, "//div[contains(@class, 'modal')]//h2")
    MODAL_OVERLAY = (By.CSS_SELECTOR, "div[class*='overlay']")
    MODAL_CLOSE = (By.XPATH, "//button[contains(@class, 'close')]")
    ORDER_BUTTON = (By.XPATH, "//button[contains(text(), 'Оформить')]")
    ORDER_NUMBER = (By.XPATH, "//h2[contains(@class, 'number')]")

class PersonalAccountPageLocators:
    """Локаторы для личного кабинета"""
    PERSONAL_ACCOUNT_LINK = (By.CSS_SELECTOR, "a[class*='header__link'][href*='/account']")
    PROFILE_BUTTON = (By.XPATH, "//a[contains(text(), 'Профиль')]")
    ORDER_HISTORY_BUTTON = (By.XPATH, "//a[contains(text(), 'История')]")
    ORDER_HISTORY_LINK = (By.XPATH, "//a[contains(text(), 'История')]")
    EXIT_BUTTON = (By.XPATH, "//button[contains(text(), 'Выход')]")
    ORDER_ITEM = (By.CSS_SELECTOR, "li[class*='order']")

class OrdersFeedPageLocators:
    """Локаторы для ленты заказов"""
    ORDER_CARD = (By.CSS_SELECTOR, "li[class*='card']")
    ORDER_NUMBER = (By.CSS_SELECTOR, "p[class*='number']")
    MODAL_OVERLAY = (By.CSS_SELECTOR, "div[class*='overlay']")
    MODAL_CLOSE = (By.XPATH, "//button[contains(@class, 'close')]")
    TOTAL_ORDERS_COUNT = (By.XPATH, "//p[contains(text(), 'Выполнено за всё время')]/following-sibling::p")
    TODAY_ORDERS_COUNT = (By.XPATH, "//p[contains(text(), 'Выполнено за сегодня')]/following-sibling::p")
    IN_PROGRESS_SECTION = (By.XPATH, "//p[contains(text(), 'В работе')]/following-sibling::div")
