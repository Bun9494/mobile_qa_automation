"""Products list and product details screens: behaviour shared by Android and iOS."""
from core.base_page import BasePage


def to_number(price_text):
    """'$ 29.99' -> 29.99"""
    return float(price_text.replace("$", "").strip())


def join_lists(seen, visible):
    """Adds newly visible items to the list, without repeating the ones still on screen."""
    for size in range(min(len(seen), len(visible)), 0, -1):
        if seen[-size:] == visible[:size]:
            return seen + visible[size:]
    return seen + visible


class ProductsPage(BasePage):
    # ---------- Locators: each platform file fills these in ----------
    PRICE = None
    SORT = None
    SORT_PRICE_ASCENDING = None

    # ---------- Actions ----------
    def product_named(self, name):
        """The locator of one product in the list. Each platform builds it its own way."""
        raise NotImplementedError

    def open_product(self, name):
        """Example: open_product("Sauce Labs Backpack")"""
        product = self.product_named(name)
        self.scroll_to(product)
        self.click(product)

    def sort_by_price_ascending(self):
        self.click(self.SORT)
        self.click(self.SORT_PRICE_ASCENDING)
        self.wait_until_visible(self.PRICE)

    def all_prices(self):
        """Reads prices from top to bottom, scrolling until the end of the list.

        Products with the same price can be merged between two screens. That does not
        affect the order, which is what B2 checks.
        """
        prices = []
        more = True
        while more:
            visible = [to_number(e.text) for e in self.driver.find_elements(*self.PRICE)]
            prices = join_lists(prices, visible)
            more = self.scroll_down()
        visible = [to_number(e.text) for e in self.driver.find_elements(*self.PRICE)]
        return join_lists(prices, visible)

    def wait_until_app_is_ready(self):
        """Waits for the first screen after the app starts. Each platform does it its own way."""
        raise NotImplementedError

    def scroll_down(self):
        """Scrolls part of a screen. Returns False at the end of the list."""
        raise NotImplementedError


class ProductDetailsPage(BasePage):
    # ---------- Locators: each platform file fills these in ----------
    NAME = None
    PRICE = None
    ADD_TO_CART = None
    CART = None
    CART_BADGE = None

    # ---------- Actions ----------
    def name(self):
        return self.text_of(self.NAME)

    def price(self):
        return self.text_of(self.PRICE)

    def add_to_cart(self):
        self.click(self.ADD_TO_CART)

    def cart_badge(self):
        return self.text_of(self.CART_BADGE)

    def open_cart(self):
        self.click(self.CART)
