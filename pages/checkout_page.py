"""Address, payment, review and complete screens: behaviour shared by Android and iOS."""
from core.base_page import BasePage


class AddressPage(BasePage):
    # ---------- Locators: each platform file fills these in ----------
    FIELDS = {}  # field name -> input locator
    ERRORS = {}  # field label -> (error message, red error icon)
    TO_PAYMENT = None

    # ---------- Actions ----------
    def enter_address(self, address):
        for name, locator in self.FIELDS.items():
            self.type_into(locator, address[name])

    def continue_to_payment(self):
        self.scroll_to(self.TO_PAYMENT)
        self.click(self.TO_PAYMENT)

    def field_has_error(self, field_label):
        message, icon = self.ERRORS[field_label]
        self.scroll_to(message)
        return self.is_visible(message) and self.is_visible(icon)


class PaymentPage(BasePage):
    # ---------- Locators: each platform file fills these in ----------
    FIELDS = {}
    REVIEW_ORDER = None

    # ---------- Actions ----------
    def enter_card_details(self, card):
        for name, locator in self.FIELDS.items():
            self.type_into(locator, card[name])

    def review_order(self):
        self.click(self.REVIEW_ORDER)


class ReviewPage(BasePage):
    # ---------- Locators: each platform file fills these in ----------
    PLACE_ORDER = None

    # ---------- Actions ----------
    def place_order(self):
        self.click(self.PLACE_ORDER)


class CompletePage(BasePage):
    pass
