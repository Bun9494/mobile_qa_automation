"""Checkout pages on iOS: the locators, and what only iOS does."""
from core.ios_page import IOSPage, button, field, text
from pages.checkout_page import AddressPage, CompletePage, PaymentPage, ReviewPage


class AddressPageIOS(IOSPage, AddressPage):
    TITLE = text("Enter a shipping address")
    FIELDS = {
        "full_name": field("Rebecca Winter"),
        "address_line_1": field("Mandorley 112"),
        "city": field("Truro"),
        "zip_code": field("89750"),
        "country": field("United Kingdom"),
    }
    TO_PAYMENT = button("To Payment")

    def field_has_error(self, field_label):
        raise NotImplementedError("iOS shows one alert at a time, so TC5 is Android only")


class PaymentPageIOS(IOSPage, PaymentPage):
    TITLE = text("Enter a payment method")
    FIELDS = {
        "name": field("Maxim Winter"),
        "number": field("3258 1265 7568 7896"),
        "expiration": field("03/25"),
        "security_code": field("123"),
    }
    REVIEW_ORDER = button("Review Order")


class ReviewPageIOS(IOSPage, ReviewPage):
    TITLE = text("Review your order")
    PLACE_ORDER = button("Place Order")


class CompletePageIOS(IOSPage, CompletePage):
    TITLE = text("Checkout Complete")
