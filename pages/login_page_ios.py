"""Login pages on iOS: the locators, and what only iOS does."""
from appium.webdriver.common.appiumby import AppiumBy

from core.ios_page import IOSPage, button, by_id, text
from pages.login_page import LoginPage, MenuPage


class MenuPageIOS(IOSPage, MenuPage):
    OPEN_MENU = by_id("More-tab-item")
    LOG_IN = by_id("LogOut-menu-item")  # the app uses one button for Log In and Log Out


class LoginPageIOS(IOSPage, LoginPage):
    TITLE = text("Login")
    USERNAME = AppiumBy.IOS_CLASS_CHAIN, "**/XCUIElementTypeTextField[1]"
    PASSWORD = AppiumBy.IOS_CLASS_CHAIN, "**/XCUIElementTypeSecureTextField[1]"
    SUBMIT = button("Login")

    def error_message(self):
        """iOS shows login errors in an alert: a title, then the message."""
        alert = self.wait().until(lambda driver: driver.switch_to.alert, "No alert was shown")
        return alert.text.split("\n")[-1]
