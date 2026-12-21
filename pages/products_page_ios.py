"""Products pages on iOS: the locators, and what only iOS does.

Not run yet. Locators mirror the Android page and assume the same ids on iOS.
"""
from core.ios_page import IOSPage, by_accessibility_id, by_accessibility_id_and_text, by_text
from pages.products_page import ProductDetailsPage, ProductsPage


class ProductsPageIOS(IOSPage, ProductsPage):
    # ---------- Locators ----------
    TITLE = by_accessibility_id_and_text("productTV", "Products")
    PRICE = by_accessibility_id("priceTV")
    SORT = by_accessibility_id("sortIV")
    SORT_PRICE_ASCENDING = by_text("Price - Ascending")
    SORT_PRICE_DESCENDING = by_text("Price - Descending")

    # ---------- iOS-only behaviour ----------
    def product_locator(self, name):
        return by_accessibility_id_and_text("titleTV", name)

    def wait_for_products_screen(self):
        self.wait_until_visible(self.TITLE, timeout=40)

    def scroll_down_once(self):
        before = self.driver.page_source
        self.driver.execute_script("mobile: scroll", {"direction": "down"})
        return self.driver.page_source != before


class ProductDetailsPageIOS(IOSPage, ProductDetailsPage):
    # ---------- Locators ----------
    TITLE = by_accessibility_id("productHeightLightsTV")
    NAME = by_accessibility_id("productTV")
    ADD_TO_CART = by_accessibility_id("cartBt")
    CART = by_accessibility_id("cartRL")
    CART_BADGE = by_accessibility_id("cartTV")
