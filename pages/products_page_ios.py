"""Products pages on iOS: the locators, and what only iOS does."""
from appium.webdriver.common.appiumby import AppiumBy

from core.ios_page import IOSPage, button, by_id, text_in
from pages.products_page import ProductDetailsPage, ProductsPage


class ProductsPageIOS(IOSPage, ProductsPage):
    TITLE = by_id("Catalog-screen")
    PRODUCT_IMAGE = by_id("Product Image")
    PRICE = by_id("Product Price")
    SORT = AppiumBy.IOS_PREDICATE, "type == 'XCUIElementTypeButton' AND name CONTAINS 'Sort'"
    SORT_PRICE_ASCENDING = button("Price - Ascending")

    def wait_until_ready(self):
        self.wait_until_visible(self.TITLE, timeout=40)

    def scroll_down(self):
        before = self.driver.page_source
        self.driver.execute_script("mobile: scroll", {"direction": "down"})
        return self.driver.page_source != before


class ProductDetailsPageIOS(IOSPage, ProductDetailsPage):
    TITLE = by_id("ProductDetails-screen")
    NAME = text_in("ProductDetails-screen", 1)
    PRICE = by_id("Price")
    ADD_TO_CART = by_id("AddToCart")
    CART = by_id("Cart-tab-item")
    CART_BADGE = (
        AppiumBy.IOS_PREDICATE,
        "type == 'XCUIElementTypeStaticText' AND label MATCHES '[0-9]+' AND name != 'Amount'",
    )
