"""Cart pages on iOS: the locators, and what only iOS does."""
from appium.webdriver.common.appiumby import AppiumBy

from core.ios_page import IOSPage, by_id
from pages.cart_page import CartPage


class CartPageIOS(IOSPage, CartPage):
    TITLE = by_id("Cart-screen")
    PRODUCT_NAME = (
        AppiumBy.IOS_PREDICATE,
        "type == 'XCUIElementTypeStaticText' AND label BEGINSWITH 'Sauce Labs'",
    )
    PRODUCT_PRICE = (
        AppiumBy.IOS_PREDICATE,
        "type == 'XCUIElementTypeStaticText' AND label BEGINSWITH '$'",
    )
    CHECKOUT = by_id("ProceedToCheckout")
