"""Starts an Appium session for the chosen platform."""
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.options.ios import XCUITestOptions

from config import settings

OPTIONS = {"android": UiAutomator2Options, "ios": XCUITestOptions}


def create_driver(platform):
    options = OPTIONS[platform]().load_capabilities(settings.get_capabilities(platform))
    return webdriver.Remote(settings.APPIUM_URL, options=options)
