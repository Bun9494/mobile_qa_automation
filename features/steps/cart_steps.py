import logging

from behave import then, when

logger = logging.getLogger(__name__)


@when("I add the product to the cart")
def step_add_product(context):
    """Tap Add to cart on the product screen."""
    context.pages.product_details.add_to_cart()


@then('the cart badge shows "{count}"')
def step_check_badge(context, count):
    """Check the number on the cart icon."""
    actual = context.pages.product_details.cart_badge()
    assert actual == count, f"Expected badge {count}, got {actual}"


@when("I open the cart")
def step_open_cart(context):
    """Tap the cart icon."""
    context.pages.product_details.open_cart()
    assert context.pages.cart.is_open(), "Cart did not open"


@then("the cart shows the product name and price")
def step_check_cart(context):
    """Compare the cart with the name and price saved when the product was opened."""
    actual = (context.pages.cart.product_name(), context.pages.cart.product_price())
    logger.info("In the cart: %s, %s", *actual)
    assert actual == context.product, f"Expected {context.product}, got {actual}"
