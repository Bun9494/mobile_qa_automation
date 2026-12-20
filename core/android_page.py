"""What every Android page needs: ways to find elements, and scrolling."""
from appium.webdriver.common.appiumby import AppiumBy
from selenium.common.exceptions import NoSuchElementException

from config.settings import get_capabilities
from core.base_page import BasePage

PACKAGE = get_capabilities("android")["appium:appPackage"]


def by_resource_id(name):
    return AppiumBy.ID, f"{PACKAGE}:id/{name}"


def by_text(text):
    return AppiumBy.ANDROID_UIAUTOMATOR, f'new UiSelector().text("{text}")'


def by_resource_id_and_text(name, text):
    """Some screens reuse the same id, so the screen title is found by id and text together."""
    return (
        AppiumBy.ANDROID_UIAUTOMATOR,
        f'new UiSelector().resourceId("{PACKAGE}:id/{name}").text("{text}")',
    )


class AndroidPage(BasePage):
    def scroll_to(self, locator):
        strategy, value = locator
        if self.driver.find_elements(*locator):
            return
        if strategy == AppiumBy.ID:
            target = f'new UiSelector().resourceId("{value}")'
        elif value.startswith("new UiSelector()"):
            target = value
        else:
            return
        try:
            self.driver.find_element(
                AppiumBy.ANDROID_UIAUTOMATOR,
                f"new UiScrollable(new UiSelector().scrollable(true)).scrollIntoView({target})",
            )
        except NoSuchElementException:
            pass  # the next wait_until_visible() reports the missing element clearly

    def scroll_to_top(self):
        self.driver.find_elements(
            AppiumBy.ANDROID_UIAUTOMATOR,
            "new UiScrollable(new UiSelector().scrollable(true)).scrollToBeginning(5)",
        )
