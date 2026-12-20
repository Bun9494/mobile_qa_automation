"""Checkout pages on iOS: the locators.

NOT YET RUN. The locators mirror the Android page and assume the iOS build
uses the same identifiers as accessibility IDs. Check them in Appium Inspector
before the first iOS run.
"""
from core.ios_page import IOSPage, by_accessibility_id, by_accessibility_id_and_text
from pages.checkout_page import AddressPage, CompletePage, PaymentPage, ReviewPage


class AddressPageIOS(IOSPage, AddressPage):
    # ---------- Locators ----------
    TITLE = by_accessibility_id_and_text("enterShippingAddressTV", "Enter a shipping address")
    FIELDS = {
        "full_name": by_accessibility_id("fullNameET"),
        "address_line_1": by_accessibility_id("address1ET"),
        "city": by_accessibility_id("cityET"),
        "zip_code": by_accessibility_id("zipET"),
        "country": by_accessibility_id("countryET"),
    }
    ERRORS = {
        "Full Name": (
            by_accessibility_id("fullNameErrorTV"),
            by_accessibility_id("fullNameErrorIV"),
        ),
        "Address Line 1": (
            by_accessibility_id("address1ErrorTV"),
            by_accessibility_id("address1ErrorIV"),
        ),
        "City": (by_accessibility_id("cityErrorTV"), by_accessibility_id("cityIV")),
        "Zip Code": (by_accessibility_id("zipErrorTV"), by_accessibility_id("zipIV")),
        "Country": (by_accessibility_id("countryErrorTV"), by_accessibility_id("countryIV")),
    }
    TO_PAYMENT = by_accessibility_id("paymentBtn")


class PaymentPageIOS(IOSPage, PaymentPage):
    # ---------- Locators ----------
    TITLE = by_accessibility_id("enterPaymentMethodTV")
    FIELDS = {
        "name": by_accessibility_id("nameET"),
        "number": by_accessibility_id("cardNumberET"),
        "expiration": by_accessibility_id("expirationDateET"),
        "security_code": by_accessibility_id("securityCodeET"),
    }
    REVIEW_ORDER = by_accessibility_id("paymentBtn")


class ReviewPageIOS(IOSPage, ReviewPage):
    # ---------- Locators ----------
    TITLE = by_accessibility_id_and_text("enterShippingAddressTV", "Review your order")
    PLACE_ORDER = by_accessibility_id("paymentBtn")


class CompletePageIOS(IOSPage, CompletePage):
    # ---------- Locators ----------
    TITLE = by_accessibility_id("completeTV")
