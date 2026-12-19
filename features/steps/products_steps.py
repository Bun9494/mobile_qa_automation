import logging

from behave import given, then, when

logger = logging.getLogger(__name__)


@given("I am on the Products screen")
@then("the Products screen is shown")
def step_products_shown(context):
    """Check that the Products screen is open. Used as a Given and as a Then."""
    assert context.pages.products.is_open(), "Products screen is not shown"


@given("I have opened a product")
def step_open_product(context):
    """Open the first product and remember its name and price for the cart check."""
    context.pages.products.open_first_product()
    details = context.pages.product_details
    assert details.is_open(), "Product screen did not open"
    context.product = (details.name(), details.price())
    logger.info("Opened product: %s, %s", *context.product)


@when("I sort the products by price ascending")
def step_sort_products(context):
    """Tap the sort icon, then Price - Ascending."""
    context.pages.products.sort_by_price_ascending()


@then("the products are listed from lowest to highest price")
def step_check_sorting(context):
    """Read every price by scrolling to the end of the list, then check the order."""
    prices = context.pages.products.all_prices()
    logger.info("Prices found: %s", prices)
    assert len(prices) > 1, f"Not enough products to compare: {prices}"
    assert prices == sorted(prices), f"Prices are not in order: {prices}"
