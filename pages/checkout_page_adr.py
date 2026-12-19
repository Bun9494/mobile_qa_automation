"""Checkout pages on Android: the locators, and what only Android does."""
from core.android_page import AndroidPage, by_id, title
from pages.checkout_page import AddressPage, CompletePage, PaymentPage, ReviewPage


class AddressPageAdr(AndroidPage, AddressPage):
    TITLE = title("enterShippingAddressTV", "Enter a shipping address")
    FIELDS = {
        "full_name": by_id("fullNameET"),
        "address_line_1": by_id("address1ET"),
        "city": by_id("cityET"),
        "zip_code": by_id("zipET"),
        "country": by_id("countryET"),
    }
    # label -> (message, red error icon)
    ERRORS = {
        "Full Name": (by_id("fullNameErrorTV"), by_id("fullNameErrorIV")),
        "Address Line 1": (by_id("address1ErrorTV"), by_id("address1ErrorIV")),
        "City": (by_id("cityErrorTV"), by_id("cityIV")),
        "Zip Code": (by_id("zipErrorTV"), by_id("zipIV")),
        "Country": (by_id("countryErrorTV"), by_id("countryIV")),
    }
    TO_PAYMENT = by_id("paymentBtn")

    def field_has_error(self, field_label):
        message, icon = self.ERRORS[field_label]
        self.scroll_to(message)
        return self.is_visible(message) and self.is_visible(icon)


class PaymentPageAdr(AndroidPage, PaymentPage):
    TITLE = by_id("enterPaymentMethodTV")
    FIELDS = {
        "name": by_id("nameET"),
        "number": by_id("cardNumberET"),
        "expiration": by_id("expirationDateET"),
        "security_code": by_id("securityCodeET"),
    }
    REVIEW_ORDER = by_id("paymentBtn")


class ReviewPageAdr(AndroidPage, ReviewPage):
    TITLE = title("enterShippingAddressTV", "Review your order")
    PLACE_ORDER = by_id("paymentBtn")


class CompletePageAdr(AndroidPage, CompletePage):
    TITLE = by_id("completeTV")
