# Run this file:      .venv/bin/behave features/checkout.feature
# Run one scenario:   .venv/bin/behave --tags=@B1
# Device and users come from .env (see README)

@checkout @regression
Feature: Checkout
  Logged-in users enter an address and payment details, then place the order.

  Background:
    Given I have the product "Sauce Labs Backpack" in the cart
    And I proceed to checkout
    And I log in with the below account:
      | username   | password   |
      | normal     | normal     |
    And I am on the address screen

  @TC5 @Checkout-TC07 @P1 @android @ios
  Scenario: [TC5] Required address fields cannot be empty
    When I continue to payment without an address
    Then these address fields show an error:
      | field          |
      | Full Name      |
      | Address Line 1 |
      | City           |
      | Zip Code       |
      | Country        |
    And I am still on the address screen

  @B1 @Checkout-TC03 @P0 @smoke @e2e @android @ios
  Scenario: [B1] Complete an order
    When I enter a valid address
    And I enter valid payment details
    And I place the order
    Then the Checkout Complete screen is shown
