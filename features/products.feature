# Run this file:      .venv/bin/behave features/products.feature
# Run one scenario:   .venv/bin/behave --tags=@B2
# Device and users come from .env (see README)

@products @regression
Feature: Products
  Users can sort the product list.

  @B2 @P2 @android @ios
  Scenario Outline: [B2] Sort products by price, <order>
    Given I am on the Products screen
    When I sort the products by price "<order>"
    Then the products are listed by price "<order>"

    Examples:
      | order      |
      | ascending  |
      | descending |
