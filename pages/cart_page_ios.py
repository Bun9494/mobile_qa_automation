"""Cart pages on iOS: the locators.

Not run yet. Locators mirror the Android page and assume the same ids on iOS.
"""
from core.ios_page import IOSPage, by_accessibility_id, by_accessibility_id_and_text
from pages.cart_page import CartPage


class CartPageIOS(IOSPage, CartPage):
    # ---------- Locators ----------
    TITLE = by_accessibility_id_and_text("productTV", "My Cart")
    PRODUCT_NAME = by_accessibility_id("titleTV")
    PRODUCT_PRICE = by_accessibility_id("priceTV")
    CHECKOUT = by_accessibility_id("cartBt")
