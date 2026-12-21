"""Products and product details screens: Android locators and scrolling."""
from appium.webdriver.common.appiumby import AppiumBy

from core.android_page import PACKAGE, AndroidPage, by_resource_id, by_resource_id_and_text, by_text
from pages.products_page import ProductDetailsPage, ProductsPage


class ProductsPageAdr(AndroidPage, ProductsPage):
    # ---------- Locators ----------
    TITLE = by_resource_id_and_text("productTV", "Products")
    PRICE = by_resource_id("priceTV")
    SORT = by_resource_id("sortIV")
    SORT_PRICE_ASCENDING = by_text("Price - Ascending")
    SORT_PRICE_DESCENDING = by_text("Price - Descending")

    # ---------- Android-only behaviour ----------
    def product_locator(self, name):
        # all products share the same ids: find the name by text, then take the
        # picture next to it (only the picture is tappable)
        name_selector = f'new UiSelector().resourceId("{PACKAGE}:id/titleTV").text("{name}")'
        picture_selector = f'new UiSelector().resourceId("{PACKAGE}:id/productIV")'
        picture_next_to_name = name_selector + ".fromParent(" + picture_selector + ")"
        return AppiumBy.ANDROID_UIAUTOMATOR, picture_next_to_name

    def wait_for_products_screen(self):
        self.wait_until_visible(self.TITLE, timeout=40)

    def scroll_down_once(self):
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
    # ---------- Locators ----------
    TITLE = by_resource_id("productHeightLightsTV")
    NAME = by_resource_id("productTV")
    ADD_TO_CART = by_resource_id("cartBt")
    CART = by_resource_id("cartRL")
    CART_BADGE = by_resource_id("cartTV")
