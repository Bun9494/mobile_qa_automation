"""Login pages on iOS: the locators.

NOT YET RUN. The locators mirror the Android page and assume the iOS build
uses the same identifiers as accessibility IDs. Check them in Appium Inspector
before the first iOS run.
"""
from core.ios_page import IOSPage, by_accessibility_id, by_text
from pages.login_page import LoginPage, MenuPage


class MenuPageIOS(IOSPage, MenuPage):
    # ---------- Locators ----------
    OPEN_MENU = by_accessibility_id("menuIV")
    LOG_IN = by_text("Log In")


class LoginPageIOS(IOSPage, LoginPage):
    # ---------- Locators ----------
    TITLE = by_accessibility_id("loginTV")
    USERNAME = by_accessibility_id("nameET")
    PASSWORD = by_accessibility_id("passwordET")
    SUBMIT = by_accessibility_id("loginBtn")
    USERNAME_ERROR = by_accessibility_id("nameErrorTV")
    PASSWORD_ERROR = by_accessibility_id("passwordErrorTV")
