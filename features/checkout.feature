@checkout @regression
Feature: Checkout
  Logged-in users enter an address and payment details, then place the order.

  Background:
    Given I have a product in the cart
    And I proceed to checkout
    And I log in with the below account:
      | username   | password   |
      | normal     | normal     |
    And I am on the address screen

  # iOS shows one alert at a time instead of an error on each field
  @TC5 @required @negative @android
  @Checkout-TC07 @Checkout-AC04 @P1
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

  @B1 @bonus @positive @smoke @e2e @android @ios
  @Checkout-TC03 @Checkout-AC09 @P0
  Scenario: [B1] Complete an order
    When I enter a valid address
    And I enter valid payment details
    And I place the order
    Then the Checkout Complete screen is shown
