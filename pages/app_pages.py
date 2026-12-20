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
from pages.cart_page import CartPage
from pages.checkout_page import AddressPage, CompletePage, PaymentPage, ReviewPage
from pages.login_page import LoginPage, MenuPage
from pages.products_page import ProductDetailsPage, ProductsPage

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


class AppPages:
    """Example: context.pages.login is LoginPageAdr on Android and LoginPageIOS on iOS.

    Each page is written out with its type, so the editor can jump to its methods.
    """

    def __init__(self, driver, platform):
        pages = PAGES[platform]
        self.menu: MenuPage = pages["menu"](driver)
        self.login: LoginPage = pages["login"](driver)
        self.products: ProductsPage = pages["products"](driver)
        self.product_details: ProductDetailsPage = pages["product_details"](driver)
        self.cart: CartPage = pages["cart"](driver)
        self.address: AddressPage = pages["address"](driver)
        self.payment: PaymentPage = pages["payment"](driver)
        self.review: ReviewPage = pages["review"](driver)
        self.complete: CompletePage = pages["complete"](driver)
