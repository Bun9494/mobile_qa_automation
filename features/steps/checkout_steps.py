from behave import given, then, when

from config.settings import TEST_DATA
from core.context import AppContext


@given('I have the product "{name}" in the cart')
def step_product_in_cart(context: AppContext, name):
    """Reuse the product and cart steps to get to a cart with one product."""
    context.execute_steps(
        f"""
        Given I have opened the product "{name}"
        When I add the product to the cart
        And I open the cart
        """
    )


@given("I proceed to checkout")
def step_proceed_to_checkout(context: AppContext):
    """Tap Proceed To Checkout. A logged-out user is sent to the Login screen."""
    context.pages.cart.proceed_to_checkout()
    assert context.pages.login.title_is_visible(), "Login screen did not open"


@given("I am on the address screen")
def step_on_address(context: AppContext):
    """Check that login continued to the address screen."""
    assert context.pages.address.title_is_visible(), "Address screen did not open"


@when("I continue to payment without an address")
def step_continue_without_address(context: AppContext):
    """Tap To Payment with every address field empty."""
    context.pages.address.continue_to_payment()


@then("these address fields show an error:")
def step_check_address_errors(context: AppContext):
    """Check every field in the table, then list all the ones with no error."""
    missing = []
    for row in context.table:
        label = row["field"]
        if not context.pages.address.field_has_error(label):
            missing.append(label)

    assert not missing, "No error shown for: " + ", ".join(missing)


@then("I am still on the address screen")
def step_still_on_address(context: AppContext):
    """Scroll up to the title and check that the user was not moved to payment."""
    context.pages.address.scroll_to_top()
    assert context.pages.address.title_is_visible(), "The address screen is no longer shown"


@when("I enter a valid address")
def step_enter_address(context: AppContext):
    """Fill in the address from config/test_data.json and tap To Payment."""
    context.pages.address.enter_address(TEST_DATA["address"])
    context.pages.address.continue_to_payment()
    assert context.pages.payment.title_is_visible(), "Payment screen did not open"


@when("I enter valid payment details")
def step_enter_payment(context: AppContext):
    """Fill in the card from config/test_data.json and tap Review Order."""
    context.pages.payment.enter_card_details(TEST_DATA["card"])
    context.pages.payment.review_order()
    assert context.pages.review.title_is_visible(), "Review screen did not open"


@when("I place the order")
def step_place_order(context: AppContext):
    """Tap Place Order on the review screen."""
    context.pages.review.place_order()


@then("the Checkout Complete screen is shown")
def step_check_complete(context: AppContext):
    """Check that the order finished."""
    assert context.pages.complete.title_is_visible(), "Checkout Complete screen is not shown"
