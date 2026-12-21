# Run this file:      .venv/bin/behave features/cart.feature
# Run one scenario:   .venv/bin/behave --tags=@TC4
# Device and users come from .env (see README)

@cart @regression
Feature: Cart
  Users add a product to the cart and see it there.

  @TC4 @Checkout-TC01 @P0 @android @ios
  Scenario: [TC4] Add a product to the cart
    Given I have opened the product "Sauce Labs Backpack"
    When I add the product to the cart
    Then the cart badge shows "1"
    When I open the cart
    Then the cart shows the product "Sauce Labs Backpack" with the price "$ 29.99"
