import logging

from behave import given, then, when
from core.context import AppContext

logger = logging.getLogger(__name__)


@given("I am on the Products screen")
@then("the Products screen is shown")
def step_products_shown(context: AppContext):
    assert context.pages.products.title_is_visible(), "Products screen is not shown"


@given('I have opened the product "{name}"')
def step_open_product(context: AppContext, name):
    context.pages.products.open_product(name)

    details = context.pages.product_details
    assert details.title_is_visible(), "Product screen did not open"

    opened_name = details.name()
    assert opened_name == name, "Opened " + opened_name + ", expected " + name
    logger.info("Opened product: %s", opened_name)


def put_in_order(prices, order):
    if order == "ascending":
        return sorted(prices)
    else:
        return sorted(prices, reverse=True)


@when('I sort the products by price "{order}"')
def step_sort_products(context: AppContext, order):
    context.pages.products.sort_by_price(order)


@then('the products are listed by price "{order}"')
def step_check_sorting(context: AppContext, order):
    screens = context.pages.products.prices_on_each_screen()
    logger.info("Prices on each screen (%s): %s", order, screens)

    # each screen is in order
    for prices in screens:
        assert prices == put_in_order(prices, order), f"Not in {order} order on one screen: {prices}"

    # and the screens follow each other in the same order
    first_prices = []
    for prices in screens:
        first_prices.append(prices[0])
    assert first_prices == put_in_order(first_prices, order), f"The list changed direction: {first_prices}"
