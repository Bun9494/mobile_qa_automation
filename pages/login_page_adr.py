"""Login pages on Android: the locators, and what only Android does."""
from core.android_page import AndroidPage, by_id, by_text
from pages.login_page import LoginPage, MenuPage


class MenuPageAdr(AndroidPage, MenuPage):
    OPEN_MENU = by_id("menuIV")
    LOG_IN = by_text("Log In")


class LoginPageAdr(AndroidPage, LoginPage):
    TITLE = by_id("loginTV")
    USERNAME = by_id("nameET")
    PASSWORD = by_id("passwordET")
    SUBMIT = by_id("loginBtn")
    USERNAME_ERROR = by_id("nameErrorTV")
    PASSWORD_ERROR = by_id("passwordErrorTV")

    def error_message(self):
        """The message appears under the username or under the password."""

        def message(driver):
            for locator in (self.USERNAME_ERROR, self.PASSWORD_ERROR):
                for element in driver.find_elements(*locator):
                    if element.text:
                        return element.text
            return False

        return self.wait().until(message, "No login error was shown")
