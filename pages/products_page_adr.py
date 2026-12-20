"""Products pages on Android: the locators, and what only Android does."""
from appium.webdriver.common.appiumby import AppiumBy

from core.android_page import PACKAGE, AndroidPage, by_resource_id, by_resource_id_and_text, by_text
from pages.products_page import ProductDetailsPage, ProductsPage


class ProductsPageAdr(AndroidPage, ProductsPage):
    # ---------- Locators ----------
    TITLE = by_resource_id_and_text("productTV", "Products")
    PRICE = by_resource_id("priceTV")
    SORT = by_resource_id("sortIV")
    SORT_PRICE_ASCENDING = by_text("Price - Ascending")

    # Android's own pop-up about 16 KB pages, shown on new Android versions
    SYSTEM_POPUP_DISMISS = by_text("Don't Show Again")

    # ---------- Android-only behaviour ----------
    def product_named(self, name):
        """The picture of the product with this name. Only the picture can be tapped.

        Every product has the same ids, so: find the name by its text, then take
        the picture next to it.
        """
        product_name = f'new UiSelector().resourceId("{PACKAGE}:id/titleTV").text("{name}")'
        product_picture = f'new UiSelector().resourceId("{PACKAGE}:id/productIV")'
        picture_next_to_name = product_name + ".fromParent(" + product_picture + ")"
        return AppiumBy.ANDROID_UIAUTOMATOR, picture_next_to_name

    def wait_until_app_is_ready(self):
        """Closes Android's compatibility pop-up if it shows, then waits for the Products screen."""
        self.close_system_popup()
        self.wait_until_visible(self.TITLE, timeout=40)

    def close_system_popup(self):
        """New Android versions show a pop-up about 16 KB pages when the app starts.

        It covers the app, so it is closed first. On a device that does not show it,
        this waits 5 seconds and carries on.
        """
        if self.is_visible(self.SYSTEM_POPUP_DISMISS, timeout=5):
            self.click(self.SYSTEM_POPUP_DISMISS)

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
    # ---------- Locators ----------
    TITLE = by_resource_id("productHeightLightsTV")
    NAME = by_resource_id("productTV")
    PRICE = by_resource_id("priceTV")
    ADD_TO_CART = by_resource_id("cartBt")
    CART = by_resource_id("cartRL")
    CART_BADGE = by_resource_id("cartTV")
