"""Checkout pages on Android: the locators."""
from core.android_page import AndroidPage, by_resource_id, by_resource_id_and_text
from pages.checkout_page import AddressPage, CompletePage, PaymentPage, ReviewPage


class AddressPageAdr(AndroidPage, AddressPage):
    # ---------- Locators ----------
    TITLE = by_resource_id_and_text("enterShippingAddressTV", "Enter a shipping address")
    FIELDS = {
        "full_name": by_resource_id("fullNameET"),
        "address_line_1": by_resource_id("address1ET"),
        "city": by_resource_id("cityET"),
        "zip_code": by_resource_id("zipET"),
        "country": by_resource_id("countryET"),
    }
    ERRORS = {
        "Full Name": (by_resource_id("fullNameErrorTV"), by_resource_id("fullNameErrorIV")),
        "Address Line 1": (by_resource_id("address1ErrorTV"), by_resource_id("address1ErrorIV")),
        "City": (by_resource_id("cityErrorTV"), by_resource_id("cityIV")),
        "Zip Code": (by_resource_id("zipErrorTV"), by_resource_id("zipIV")),
        "Country": (by_resource_id("countryErrorTV"), by_resource_id("countryIV")),
    }
    TO_PAYMENT = by_resource_id("paymentBtn")


class PaymentPageAdr(AndroidPage, PaymentPage):
    # ---------- Locators ----------
    TITLE = by_resource_id("enterPaymentMethodTV")
    FIELDS = {
        "name": by_resource_id("nameET"),
        "number": by_resource_id("cardNumberET"),
        "expiration": by_resource_id("expirationDateET"),
        "security_code": by_resource_id("securityCodeET"),
    }
    REVIEW_ORDER = by_resource_id("paymentBtn")


class ReviewPageAdr(AndroidPage, ReviewPage):
    # ---------- Locators ----------
    TITLE = by_resource_id_and_text("enterShippingAddressTV", "Review your order")
    PLACE_ORDER = by_resource_id("paymentBtn")


class CompletePageAdr(AndroidPage, CompletePage):
    # ---------- Locators ----------
    TITLE = by_resource_id("completeTV")
