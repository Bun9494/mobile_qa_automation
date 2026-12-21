"""iOS base page: locator helpers and scrolling. Not run yet (no iOS build)."""
from appium.webdriver.common.appiumby import AppiumBy

from core.base_page import BasePage


def by_accessibility_id(name):
    return AppiumBy.ACCESSIBILITY_ID, name


def by_text(label):
    return AppiumBy.IOS_PREDICATE, f"label == '{label}'"


def by_accessibility_id_and_text(name, text):
    # some screens reuse the same id, so match id + text
    return AppiumBy.IOS_PREDICATE, f"name == '{name}' AND label == '{text}'"


class IOSPage(BasePage):
    def scroll_to(self, locator):
        for _ in range(5):
            elements = self.driver.find_elements(*locator)
            if elements and elements[0].is_displayed():
                return
            self.driver.execute_script("mobile: swipe", {"direction": "up"})

    def scroll_to_top(self):
        self.driver.execute_script("mobile: swipe", {"direction": "down"})
