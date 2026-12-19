"""Gives the steps one object with every page, using the right classes for the platform."""
from pages import (
    cart_page_adr,
    cart_page_ios,
    checkout_page_adr,
    checkout_page_ios,
    login_page_adr,
    login_page_ios,
    products_page_adr,
    products_page_ios,
)

PAGES = {
    "android": {
        "menu": login_page_adr.MenuPageAdr,
        "login": login_page_adr.LoginPageAdr,
        "products": products_page_adr.ProductsPageAdr,
        "product_details": products_page_adr.ProductDetailsPageAdr,
        "cart": cart_page_adr.CartPageAdr,
        "address": checkout_page_adr.AddressPageAdr,
        "payment": checkout_page_adr.PaymentPageAdr,
        "review": checkout_page_adr.ReviewPageAdr,
        "complete": checkout_page_adr.CompletePageAdr,
    },
    "ios": {
        "menu": login_page_ios.MenuPageIOS,
        "login": login_page_ios.LoginPageIOS,
        "products": products_page_ios.ProductsPageIOS,
        "product_details": products_page_ios.ProductDetailsPageIOS,
        "cart": cart_page_ios.CartPageIOS,
        "address": checkout_page_ios.AddressPageIOS,
        "payment": checkout_page_ios.PaymentPageIOS,
        "review": checkout_page_ios.ReviewPageIOS,
        "complete": checkout_page_ios.CompletePageIOS,
    },
}


class PageFactory:
    """Example: context.pages.login is LoginPageAdr on Android and LoginPageIOS on iOS."""

    def __init__(self, driver, platform):
        for name, page_class in PAGES[platform].items():
            setattr(self, name, page_class(driver))
