import logging

from behave import then, when
from core.context import AppContext

logger = logging.getLogger(__name__)


@when("I add the product to the cart")
def step_add_product(context: AppContext):
    """Tap Add to cart on the product screen."""
    context.pages.product_details.add_to_cart()


@then('the cart badge shows "{count}"')
def step_check_badge(context: AppContext, count):
    """Check the number on the cart icon."""
    actual = context.pages.product_details.cart_badge()
    assert actual == count, f"Expected badge {count}, got {actual}"


@when("I open the cart")
def step_open_cart(context: AppContext):
    """Tap the cart icon."""
    context.pages.product_details.open_cart()
    assert context.pages.cart.title_is_visible(), "Cart did not open"


@then("the cart shows the product name and price")
def step_check_cart(context: AppContext):
    """Compare the cart with the name and price saved when the product was opened."""
    cart = context.pages.cart
    cart_name = cart.product_name()
    cart_price = cart.product_price()
    logger.info("In the cart: %s, %s", cart_name, cart_price)

    assert cart_name == context.product_name, "Name in cart: " + cart_name
    assert cart_price == context.product_price, "Price in cart: " + cart_price
