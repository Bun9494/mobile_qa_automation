"""Cart pages on Android: the locators, and what only Android does."""
from core.android_page import AndroidPage, by_id, title
from pages.cart_page import CartPage


class CartPageAdr(AndroidPage, CartPage):
    TITLE = title("productTV", "My Cart")
    PRODUCT_NAME = by_id("titleTV")
    PRODUCT_PRICE = by_id("priceTV")
    CHECKOUT = by_id("cartBt")
