import logging

from behave import then, when
from core.context import AppContext

logger = logging.getLogger(__name__)


@when("I add the product to the cart")
def step_add_product(context: AppContext):
    context.pages.product_details.add_to_cart()


@then('the cart badge shows "{count}"')
def step_check_badge(context: AppContext, count):
    actual = context.pages.product_details.cart_badge()
    assert actual == count, f"Expected badge {count}, got {actual}"


@when("I open the cart")
def step_open_cart(context: AppContext):
    context.pages.product_details.open_cart()
    assert context.pages.cart.title_is_visible(), "Cart did not open"


@then('the cart shows the product "{name}" with the price "{price}"')
def step_check_cart(context: AppContext, name, price):
    cart = context.pages.cart
    cart_name = cart.product_name()
    cart_price = cart.product_price()
    logger.info("In the cart: %s, %s", cart_name, cart_price)

    assert cart_name == name, "Name in cart: " + cart_name
    assert cart_price == price, "Price in cart: " + cart_price
