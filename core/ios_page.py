"""What every iOS page needs: ways to find elements, and scrolling.

NOT YET RUN: needs a Mac with Xcode and an iOS simulator.
All iOS locators come from https://github.com/saucelabs/my-demo-app-ios
"""
from appium.webdriver.common.appiumby import AppiumBy

from core.base_page import BasePage


def by_id(name):
    return AppiumBy.ACCESSIBILITY_ID, name


def button(label):
    return AppiumBy.IOS_PREDICATE, f"type == 'XCUIElementTypeButton' AND label == '{label}'"


def text(label):
    return AppiumBy.IOS_PREDICATE, f"type == 'XCUIElementTypeStaticText' AND label == '{label}'"


def text_in(screen, position):
    return (
        AppiumBy.IOS_CLASS_CHAIN,
        f"**/*[`name == '{screen}'`]/**/XCUIElementTypeStaticText[{position}]",
    )


def field(placeholder):
    return AppiumBy.IOS_PREDICATE, f"placeholderValue == '{placeholder}'"


class IOSPage(BasePage):
    def scroll_to(self, locator):
        for _ in range(5):
            elements = self.driver.find_elements(*locator)
            if elements and elements[0].is_displayed():
                return
            self.driver.execute_script("mobile: swipe", {"direction": "up"})

    def scroll_to_top(self):
        self.driver.execute_script("mobile: swipe", {"direction": "down"})
