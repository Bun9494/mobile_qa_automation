"""Cart screen: Android locators."""
from core.android_page import AndroidPage, by_resource_id, by_resource_id_and_text
from pages.cart_page import CartPage


class CartPageAdr(AndroidPage, CartPage):
    # ---------- Locators ----------
    TITLE = by_resource_id_and_text("productTV", "My Cart")
    PRODUCT_NAME = by_resource_id("titleTV")
    PRODUCT_PRICE = by_resource_id("priceTV")
    CHECKOUT = by_resource_id("cartBt")
