"""Menu and Login screens: Android locators."""
from core.android_page import AndroidPage, by_resource_id, by_text
from pages.login_page import LoginPage, MenuPage


class MenuPageAdr(AndroidPage, MenuPage):
    # ---------- Locators ----------
    OPEN_MENU = by_resource_id("menuIV")
    LOG_IN = by_text("Log In")


class LoginPageAdr(AndroidPage, LoginPage):
    # ---------- Locators ----------
    TITLE = by_resource_id("loginTV")
    USERNAME = by_resource_id("nameET")
    PASSWORD = by_resource_id("passwordET")
    SUBMIT = by_resource_id("loginBtn")
    USERNAME_ERROR = by_resource_id("nameErrorTV")
    PASSWORD_ERROR = by_resource_id("passwordErrorTV")
