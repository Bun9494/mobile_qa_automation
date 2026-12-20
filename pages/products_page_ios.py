"""Products pages on iOS: the locators, and what only iOS does.

NOT YET RUN. The locators mirror the Android page and assume the iOS build
uses the same identifiers as accessibility IDs. Check them in Appium Inspector
before the first iOS run.
"""
from core.ios_page import IOSPage, by_accessibility_id, by_accessibility_id_and_text, by_text
from pages.products_page import ProductDetailsPage, ProductsPage


class ProductsPageIOS(IOSPage, ProductsPage):
    # ---------- Locators ----------
    TITLE = by_accessibility_id_and_text("productTV", "Products")
    PRICE = by_accessibility_id("priceTV")
    SORT = by_accessibility_id("sortIV")
    SORT_PRICE_ASCENDING = by_text("Price - Ascending")

    # ---------- iOS-only behaviour ----------
    def product_named(self, name):
        return by_accessibility_id_and_text("titleTV", name)

    def wait_until_app_is_ready(self):
        self.wait_until_visible(self.TITLE, timeout=40)

    def scroll_down(self):
        before = self.driver.page_source
        self.driver.execute_script("mobile: scroll", {"direction": "down"})
        return self.driver.page_source != before


class ProductDetailsPageIOS(IOSPage, ProductDetailsPage):
    # ---------- Locators ----------
    TITLE = by_accessibility_id("productHeightLightsTV")
    NAME = by_accessibility_id("productTV")
    PRICE = by_accessibility_id("priceTV")
    ADD_TO_CART = by_accessibility_id("cartBt")
    CART = by_accessibility_id("cartRL")
    CART_BADGE = by_accessibility_id("cartTV")
