"""Menu and Login screens: behaviour shared by Android and iOS."""
from core.base_page import BasePage


class MenuPage(BasePage):
    OPEN_MENU = LOG_IN = None

    def open_login(self):
        self.tap(self.OPEN_MENU)
        self.tap(self.LOG_IN)


class LoginPage(BasePage):
    USERNAME = PASSWORD = SUBMIT = None

    def log_in(self, username, password):
        """An empty value leaves that field untouched."""
        if username:
            self.type_into(self.USERNAME, username)
        if password:
            self.type_into(self.PASSWORD, password)
        self.tap(self.SUBMIT)

    def error_message(self):
        raise NotImplementedError
