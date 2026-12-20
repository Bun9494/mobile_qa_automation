# Run this file:      .venv/bin/behave features/products.feature
# Run one scenario:   .venv/bin/behave --tags=@B2
# Device and users come from .env (see README)

@products @regression
Feature: Products
  Users can sort the product list.

  @B2 @P2 @android @ios
  Scenario: [B2] Sort products by price, lowest first
    Given I am on the Products screen
    When I sort the products by price ascending
    Then the products are listed from lowest to highest price
