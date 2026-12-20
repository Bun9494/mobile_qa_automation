"""Menu and Login screens: behaviour shared by Android and iOS."""
from core.base_page import BasePage


class MenuPage(BasePage):
    # ---------- Locators: each platform file fills these in ----------
    OPEN_MENU = None
    LOG_IN = None

    # ---------- Actions ----------
    def open_login(self):
        self.click(self.OPEN_MENU)
        self.click(self.LOG_IN)


class LoginPage(BasePage):
    # ---------- Locators: each platform file fills these in ----------
    USERNAME = None
    PASSWORD = None
    SUBMIT = None
    USERNAME_ERROR = None
    PASSWORD_ERROR = None

    # ---------- Actions ----------
    def log_in(self, username, password):
        """An empty value leaves that field untouched."""
        if username:
            self.type_into(self.USERNAME, username)
        if password:
            self.type_into(self.PASSWORD, password)
        self.click(self.SUBMIT)

    def error_message(self):
        """The message appears under the username or under the password."""

        def message(driver):
            for locator in (self.USERNAME_ERROR, self.PASSWORD_ERROR):
                for element in driver.find_elements(*locator):
                    if element.text:
                        return element.text
            return False

        return self.wait().until(message, "No login error was shown")
