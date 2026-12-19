"""Products pages on Android: the locators, and what only Android does."""
import time

from core.android_page import AndroidPage, by_id, by_text, title
from pages.products_page import ProductDetailsPage, ProductsPage


class ProductsPageAdr(AndroidPage, ProductsPage):
    TITLE = title("productTV", "Products")
    PRODUCT_IMAGE = by_id("productIV")
    PRICE = by_id("priceTV")
    SORT = by_id("sortIV")
    SORT_PRICE_ASCENDING = by_text("Price - Ascending")

    # Android's own pop-up about 16 KB pages, shown on new Android versions
    SYSTEM_POPUP_DISMISS = by_text("Don't Show Again")
    CLEAR_SECONDS = 3

    def wait_until_ready(self):
        """Waits for the first screen and closes Android's compatibility pop-up.

        The pop-up can appear shortly after the screen does, so the screen must stay
        clear for a few seconds before the test starts.
        """
        clear_since = None

        def ready(driver):
            nonlocal clear_since
            popup = driver.find_elements(*self.SYSTEM_POPUP_DISMISS)
            if popup:
                popup[0].click()
            if popup or not driver.find_elements(*self.TITLE):
                clear_since = None
                return False
            clear_since = clear_since or time.monotonic()
            return time.monotonic() - clear_since >= self.CLEAR_SECONDS

        self.wait(40).until(ready, "The Products screen did not open")

    def scroll_down(self):
        size = self.driver.get_window_size()
        return self.driver.execute_script(
            "mobile: scrollGesture",
            {
                "left": int(size["width"] * 0.1),
                "top": int(size["height"] * 0.3),
                "width": int(size["width"] * 0.8),
                "height": int(size["height"] * 0.5),
                "direction": "down",
                "percent": 0.6,
                "speed": 1500,
            },
        )


class ProductDetailsPageAdr(AndroidPage, ProductDetailsPage):
    TITLE = by_id("productHeightLightsTV")
    NAME = by_id("productTV")
    PRICE = by_id("priceTV")
    ADD_TO_CART = by_id("cartBt")
    CART = by_id("cartRL")
    CART_BADGE = by_id("cartTV")
