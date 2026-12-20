import logging

from behave import given, step, then

from config.settings import get_user
from core.context import AppContext

logger = logging.getLogger(__name__)


@given("I am on the Login screen")
def step_open_login(context: AppContext):
    """Open the menu and tap Log In."""
    context.pages.menu.open_login()
    assert context.pages.login.title_is_visible(), "Login screen did not open"


@step("I log in with the below account:")
def step_log_in(context: AppContext):
    """
    Fill in the Login screen and tap Login.

    The table names a user from .env, for example 'normal'. A blank cell leaves
    that field empty. Uses @step because login is a When in the login tests and
    a Given in the checkout tests.
    """
    account = context.table[0]

    if account["username"]:
        username = get_user(account["username"]).username
    else:
        username = ""

    if account["password"]:
        password = get_user(account["password"]).password
    else:
        password = ""

    logger.info("Logging in as: %s", account["username"] or "(empty username)")
    context.pages.login.log_in(username, password)


@then('I see the login error "{expected}"')
def step_check_login_error(context: AppContext, expected):
    """Compare the error on the Login screen with the expected text."""
    actual = context.pages.login.error_message()
    assert actual == expected, f"Expected '{expected}', got '{actual}'"


@then("I am still on the Login screen")
def step_still_on_login(context: AppContext):
    """Check that a refused login did not move the user to another screen."""
    assert context.pages.login.title_is_visible(), "The Login screen is no longer shown"
