"""Cart screen: behaviour shared by Android and iOS."""
from core.base_page import BasePage


class CartPage(BasePage):
    PRODUCT_NAME = PRODUCT_PRICE = CHECKOUT = None

    def product_name(self):
        return self.text_of(self.PRODUCT_NAME)

    def product_price(self):
        return self.text_of(self.PRODUCT_PRICE)

    def proceed_to_checkout(self):
        self.tap(self.CHECKOUT)
