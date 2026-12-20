"""Actions every page shares. android_page.py and ios_page.py add the rest."""
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    TIMEOUT = 15
    TITLE = None  # locator that proves this page is open

    def __init__(self, driver):
        self.driver = driver

    def wait(self, timeout=None):
        return WebDriverWait(self.driver, timeout or self.TIMEOUT)

    def wait_until_visible(self, locator, timeout=None):
        return self.wait(timeout).until(
            EC.visibility_of_element_located(locator), f"Not visible: {locator}"
        )

    def click(self, locator):
        self.wait().until(EC.element_to_be_clickable(locator), f"Not clickable: {locator}").click()

    def text_of(self, locator):
        return self.wait_until_visible(locator).text

    def is_visible(self, locator, timeout=3):
        try:
            self.wait_until_visible(locator, timeout)
            return True
        except TimeoutException:
            return False

    def type_into(self, locator, value):
        self.scroll_to(locator)
        element = self.wait_until_visible(locator)
        element.click()
        element.clear()
        element.send_keys(value)
        self.hide_keyboard()

    def hide_keyboard(self):
        if self.driver.is_keyboard_shown():
            self.driver.hide_keyboard()

    def title_is_visible(self, timeout=None):
        return self.is_visible(self.TITLE, timeout or self.TIMEOUT)

    def scroll_to(self, locator):
        raise NotImplementedError

    def scroll_to_top(self):
        raise NotImplementedError
