import logging

from behave import given, then, when
from core.context import AppContext

logger = logging.getLogger(__name__)


@given("I am on the Products screen")
@then("the Products screen is shown")
def step_products_shown(context: AppContext):
    """Check that the Products screen is open. Used as a Given and as a Then."""
    assert context.pages.products.title_is_visible(), "Products screen is not shown"


@given('I have opened the product "{name}"')
def step_open_product(context: AppContext, name):
    """Open the named product and remember its name and price for the cart check."""
    context.pages.products.open_product(name)

    details = context.pages.product_details
    assert details.title_is_visible(), "Product screen did not open"

    opened_name = details.name()
    opened_price = details.price()
    assert opened_name == name, "Opened " + opened_name + ", expected " + name

    context.product_name = opened_name
    context.product_price = opened_price
    logger.info("Opened product: %s, %s", opened_name, opened_price)


@when("I sort the products by price ascending")
def step_sort_products(context: AppContext):
    """Tap the sort icon, then Price - Ascending."""
    context.pages.products.sort_by_price_ascending()


@then("the products are listed from lowest to highest price")
def step_check_sorting(context: AppContext):
    """Read every price by scrolling to the end of the list, then check the order."""
    prices = context.pages.products.all_prices()
    logger.info("Prices found: %s", prices)
    assert len(prices) > 1, f"Not enough products to compare: {prices}"
    assert prices == sorted(prices), f"Prices are not in order: {prices}"
