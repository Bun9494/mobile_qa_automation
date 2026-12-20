# Run this file:      .venv/bin/behave features/login.feature
# Run one scenario:   .venv/bin/behave --tags=@TC2
# Device and users come from .env (see README)

@login @regression
Feature: Login
  Users log in with a username and password from Menu > Log In.

  Background:
    Given I am on the Login screen

  @TC1 @Login-TC01 @P0 @smoke @android @ios
  Scenario: [TC1] Valid user can log in
    When I log in with the below account:
      | username   | password   |
      | normal     | normal     |
    Then the Products screen is shown

  @TC2 @Login-TC06 @P1 @android @ios
  Scenario: [TC2] Username is required
    When I log in with the below account:
      | username   | password   |
      |            | normal     |
    Then I see the login error "Username is required"
    And I am still on the Login screen

  @TC3 @Login-TC07 @P0 @android @ios
  Scenario: [TC3] Locked-out user cannot log in
    When I log in with the below account:
      | username   | password   |
      | locked-out | locked-out |
    Then I see the login error "Sorry this user has been locked out."
    And I am still on the Login screen

  @Login-TC08 @P1 @android @ios
  Scenario: [Login-TC08] Password is required
    When I log in with the below account:
      | username   | password   |
      | normal     |            |
    Then I see the login error "Enter Password"
    And I am still on the Login screen
