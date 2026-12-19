@cart @regression
Feature: Cart
  Users add a product to the cart and see it there.

  @TC4 @required @positive @smoke @android @ios
  @Checkout-TC01 @Checkout-AC01 @P0
  Scenario: [TC4] Add a product to the cart
    Given I have opened a product
    When I add the product to the cart
    Then the cart badge shows "1"
    When I open the cart
    Then the cart shows the product name and price
