"""Address, payment, review and complete screens: behaviour shared by Android and iOS."""
from core.base_page import BasePage


class AddressPage(BasePage):
    FIELDS = {}  # field name -> input locator
    TO_PAYMENT = None

    def fill(self, address):
        for name, locator in self.FIELDS.items():
            self.type_into(locator, address[name])

    def continue_to_payment(self):
        self.scroll_to(self.TO_PAYMENT)
        self.tap(self.TO_PAYMENT)

    def field_has_error(self, field_label):
        raise NotImplementedError


class PaymentPage(BasePage):
    FIELDS = {}
    REVIEW_ORDER = None

    def fill(self, card):
        for name, locator in self.FIELDS.items():
            self.type_into(locator, card[name])

    def review_order(self):
        self.tap(self.REVIEW_ORDER)


class ReviewPage(BasePage):
    PLACE_ORDER = None

    def place_order(self):
        self.tap(self.PLACE_ORDER)


class CompletePage(BasePage):
    pass
