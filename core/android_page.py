"""What every Android page needs: ways to find elements, and scrolling."""
from appium.webdriver.common.appiumby import AppiumBy
from selenium.common.exceptions import NoSuchElementException

from config.settings import get_capabilities
from core.base_page import BasePage

PACKAGE = get_capabilities("android")["appium:appPackage"]


def by_id(name):
    return AppiumBy.ID, f"{PACKAGE}:id/{name}"


def by_text(text):
    return AppiumBy.ANDROID_UIAUTOMATOR, f'new UiSelector().text("{text}")'


def title(name, text):
    """Some screens reuse the same id, so the title also checks the text."""
    return (
        AppiumBy.ANDROID_UIAUTOMATOR,
        f'new UiSelector().resourceId("{PACKAGE}:id/{name}").text("{text}")',
    )


class AndroidPage(BasePage):
    def scroll_to(self, locator):
        strategy, value = locator
        if strategy != AppiumBy.ID or self.driver.find_elements(*locator):
            return
        try:
            self.driver.find_element(
                AppiumBy.ANDROID_UIAUTOMATOR,
                "new UiScrollable(new UiSelector().scrollable(true))"
                f'.scrollIntoView(new UiSelector().resourceId("{value}"))',
            )
        except NoSuchElementException:
            pass  # the next wait_until_visible() reports the missing element clearly

    def scroll_to_top(self):
        self.driver.find_elements(
            AppiumBy.ANDROID_UIAUTOMATOR,
            "new UiScrollable(new UiSelector().scrollable(true)).scrollToBeginning(5)",
        )
