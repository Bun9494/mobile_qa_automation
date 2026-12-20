"""Describes what the hooks put on Behave's context, so the editor can follow it."""
from appium.webdriver import Remote
from behave.runner import Context

from pages.app_pages import AppPages


class AppContext(Context):
    """With `context: AppContext`, the editor can jump from context.pages.login to LoginPage."""

    platform: str
    driver: Remote
    pages: AppPages
    recording: bool
    product_name: str
    product_price: str
