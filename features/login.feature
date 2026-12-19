@login @regression
Feature: Login
  Users log in with a username and password from Menu > Log In.

  Background:
    Given I am on the Login screen

  @TC1 @required @positive @smoke @android @ios
  @Login-TC01 @Login-AC01 @P0
  Scenario: [TC1] Valid user can log in
    When I log in with the below account:
      | username   | password   |
      | normal     | normal     |
    Then the Products screen is shown

  @TC2 @required @negative @android @ios
  @Login-TC06 @Login-AC02 @P1
  Scenario: [TC2] Username is required
    When I log in with the below account:
      | username   | password   |
      |            | normal     |
    Then I see the login error "Username is required"
    And I am still on the Login screen

  # The iOS app has no locked-out message in its source code
  @TC3 @required @negative @android
  @Login-TC07 @Login-AC04 @P0
  Scenario: [TC3] Locked-out user cannot log in
    When I log in with the below account:
      | username   | password   |
      | locked-out | locked-out |
    Then I see the login error "Sorry this user has been locked out."
    And I am still on the Login screen

  # The message was only checked on Android
  @negative @android
  @Login-TC08 @Login-AC03 @P1
  Scenario: [Login-TC08] Password is required
    When I log in with the below account:
      | username   | password   |
      | normal     |            |
    Then I see the login error "Enter Password"
    And I am still on the Login screen
