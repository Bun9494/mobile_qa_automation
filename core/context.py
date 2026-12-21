"""Type hints for Behave's context. Only for editor navigation."""
from appium.webdriver import Remote
from behave.runner import Context

from pages.app_pages import AppPages


class AppContext(Context):

    platform: str
    driver: Remote
    pages: AppPages
    recording: bool
    report: dict
    failure: dict
