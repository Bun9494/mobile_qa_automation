"""Products and product details screens: shared actions."""
from core.base_page import BasePage


def to_number(price_text):
    # "$ 29.99" -> 29.99
    return float(price_text.replace("$", "").strip())


class ProductsPage(BasePage):
    # ---------- Locators: each platform file fills these in ----------
    PRICE = None
    SORT = None
    SORT_PRICE_ASCENDING = None
    SORT_PRICE_DESCENDING = None

    # ---------- Actions ----------
    def product_locator(self, name):
        raise NotImplementedError

    def open_product(self, name):
        product = self.product_locator(name)
        self.scroll_to(product)
        self.click(product)

    def sort_by_price(self, order):
        # order: "ascending" or "descending"
        self.click(self.SORT)
        if order == "ascending":
            self.click(self.SORT_PRICE_ASCENDING)
        else:
            self.click(self.SORT_PRICE_DESCENDING)
        self.wait_until_visible(self.PRICE)

    def visible_prices(self):
        prices = []
        for element in self.driver.find_elements(*self.PRICE):
            prices.append(to_number(element.text))
        return prices

    def prices_on_each_screen(self):
        # read what is visible, scroll once, repeat until the list ends
        # e.g. [[7.99, 9.99, 15.99], [15.99, 29.99, 29.99], [29.99, 49.99]]
        screens = []
        more = True
        while more:
            screens.append(self.visible_prices())
            more = self.scroll_down()
        screens.append(self.visible_prices())
        return screens

    def wait_for_products_screen(self):
        raise NotImplementedError

    def scroll_down(self, times=1):
        # returns False at the end of the list
        more = True
        for _ in range(times):
            more = self.scroll_down_once()
        return more

    def scroll_down_once(self):
        raise NotImplementedError


class ProductDetailsPage(BasePage):
    # ---------- Locators: each platform file fills these in ----------
    NAME = None
    ADD_TO_CART = None
    CART = None
    CART_BADGE = None

    # ---------- Actions ----------
    def name(self):
        return self.text_of(self.NAME)

    def add_to_cart(self):
        self.click(self.ADD_TO_CART)

    def cart_badge(self):
        return self.text_of(self.CART_BADGE)

    def open_cart(self):
        self.click(self.CART)
