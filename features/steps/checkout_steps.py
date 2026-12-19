from behave import given, then, when

from config.settings import TEST_DATA


@given("I have a product in the cart")
def step_product_in_cart(context):
    """Reuse the product and cart steps to get to a cart with one product."""
    context.execute_steps(
        """
        Given I have opened a product
        When I add the product to the cart
        And I open the cart
        """
    )


@given("I proceed to checkout")
def step_proceed_to_checkout(context):
    """Tap Proceed To Checkout. A logged-out user is sent to the Login screen."""
    context.pages.cart.proceed_to_checkout()
    assert context.pages.login.is_open(), "Login screen did not open"


@given("I am on the address screen")
def step_on_address(context):
    """Check that login continued to the address screen."""
    assert context.pages.address.is_open(), "Address screen did not open"


@when("I continue to payment without an address")
def step_continue_without_address(context):
    """Tap To Payment with every address field empty."""
    context.pages.address.continue_to_payment()


@then("these address fields show an error:")
def step_check_address_errors(context):
    """Check every field in the table, then list all the ones with no error."""
    labels = [row["field"] for row in context.table]
    missing = [label for label in labels if not context.pages.address.field_has_error(label)]
    assert not missing, f"No error shown for: {', '.join(missing)}"


@then("I am still on the address screen")
def step_still_on_address(context):
    """Scroll up to the title and check that the user was not moved to payment."""
    context.pages.address.scroll_to_top()
    assert context.pages.address.is_open(), "The address screen is no longer shown"


@when("I enter a valid address")
def step_enter_address(context):
    """Fill in the address from config/test_data.json and tap To Payment."""
    context.pages.address.fill(TEST_DATA["address"])
    context.pages.address.continue_to_payment()
    assert context.pages.payment.is_open(), "Payment screen did not open"


@when("I enter valid payment details")
def step_enter_payment(context):
    """Fill in the card from config/test_data.json and tap Review Order."""
    context.pages.payment.fill(TEST_DATA["card"])
    context.pages.payment.review_order()
    assert context.pages.review.is_open(), "Review screen did not open"


@when("I place the order")
def step_place_order(context):
    """Tap Place Order on the review screen."""
    context.pages.review.place_order()


@then("the Checkout Complete screen is shown")
def step_check_complete(context):
    """Check that the order finished."""
    assert context.pages.complete.is_open(), "Checkout Complete screen is not shown"
