import logging

from behave import given, step, then

from config.settings import get_user
from core.context import AppContext

logger = logging.getLogger(__name__)


@given("I am on the Login screen")
def step_open_login(context: AppContext):
    context.pages.menu.open_login()
    assert context.pages.login.title_is_visible(), "Login screen did not open"


@step("I log in with the below account:")
def step_log_in(context: AppContext):
    # table cells are user keys from .env (normal / locked-out); blank = leave the field empty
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


@step("I log in as the {user} user")
def step_log_in_as(context: AppContext, user):
    # user details come from .env
    account = get_user(user)
    logger.info("Logging in as: %s", user)
    context.pages.login.log_in(account.username, account.password)


@then('I see the login error "{expected}"')
def step_check_login_error(context: AppContext, expected):
    actual = context.pages.login.error_message()
    assert actual == expected, f"Expected '{expected}', got '{actual}'"


@then("I am still on the Login screen")
def step_still_on_login(context: AppContext):
    assert context.pages.login.title_is_visible(), "The Login screen is no longer shown"
