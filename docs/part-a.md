# Part A: Requirements, Test Cases and Bugs

**App:** Sauce Labs My Demo App for Android 2.2.0
**Tested on:** Android 17 emulator (Pixel 10 Pro XL), 17 to 31 December 2026

## 1. Requirements

Each feature has a user story, then the acceptance criteria that must be true for it. Where the app behaves differently, there is a bug in section 3. These are my assumptions from exploring the app. On a real project I would confirm them with the product owner.

### Login

**As a** shopper, **I want** to log in with my username and password, **so that** I can check out with my own account.

| # | Acceptance Criteria |
|---|---|
| 1 | A user with a valid username and password is taken to the Products screen. |
| 2 | If Login is tapped while the username is empty, "Username is required" is shown and the user stays on Login. |
| 3 | If Login is tapped while the password is empty, "Enter Password" is shown and the user stays on Login. |
| 4 | A locked-out user is refused and sees "Sorry this user has been locked out." |
| 5 | A wrong password or unknown username is refused, with an error that does not say which one was wrong. |
| 6 | A username must match an account exactly. Capital letters do not matter. |
| 7 | The password is hidden while it is typed. |
| 8 | Tapping a username in the list on the Login screen fills in that username and its password. |
| 9 | A logged-in user can log out from Menu > Log Out. A dialog asks the user to confirm first. After logging out, the Login screen is shown and the user is no longer logged in. |

**Questions for the Product Owner**

- Should the user stay logged in after closing the app?
- Is there a limit on failed login attempts before an account is locked?
- Are there rules for the length or format of the password?
- Should login work without a network connection?

### Checkout

**As a** logged-in shopper, **I want** to enter my address and payment details and review my order, **so that** I can buy the products in my cart.

| # | Acceptance Criteria |
|---|---|
| 1 | The cart shows each product that was added, with its name, price, colour and quantity. The total follows the quantity. |
| 2 | Checkout cannot be started with an empty cart. |
| 3 | A user who is not logged in must log in after tapping Proceed To Checkout, then continues to the address screen. |
| 4 | Full Name, Address Line 1, City, Zip Code and Country are required. If To Payment is tapped while any of them is empty, each empty one shows a red error that names the field, and the user stays on the address screen. |
| 5 | Address Line 2 and State/Region are optional. |
| 6 | Zip Code accepts the postal codes of the countries the shop delivers to. |
| 7 | Name, card number, expiration date and security code are required and must be valid. If Review Order is tapped while one of them is empty or not valid, "Value looks invalid." is shown at that field and the user stays on the payment screen. |
| 8 | The review screen shows the products, addresses, payment method, delivery cost and total. The total is the products plus delivery. Only the last 4 digits of the card are shown. |
| 9 | Place Order shows Checkout Complete, and the cart is empty from that moment. |

**Questions for the Product Owner**

- Which countries does the shop deliver to?
- Which card types are accepted?
- Should the cart be kept when the user logs out or closes the app?

## 2. Test Cases

### Test Environment and Data

| Environment | Details |
|---|---|
| App | Sauce Labs My Demo App for Android 2.2.0 (`Test_App.apk`) |
| Device | Pixel 10 Pro XL emulator, Android 17 (API 37) |
| Network | Online. Login-TC18 uses airplane mode |
| App state | Fresh start before each case |

| Test Data | Value |
|---|---|
| Normal user | bod@example.com |
| Locked-out user | alice@example.com |
| Password | As given in the assignment (kept in `.env`, not here) |
| Address | Zoe Tester, 1 High Street, Truro, 12345, United Kingdom |
| Card | Zoe Tester, 4111 1111 1111 1111, 12/30, 123 |

In the test cases, the correct password is the one given in the assignment. *(empty)* means the field is left blank.

The automated tests use the same data (`config/test_data.json` and `.env`).

### Priority

| Priority | Meaning |
|---|---|
| P0 | Release blocker: customers cannot log in or buy, or account or payment data is at risk |
| P1 | Important rule. Customers can still log in and buy |
| P2 | Edge case or a variant of another case |

In each group below, the test cases are sorted by priority.

### Login

Each case starts logged out, on Menu > Log In, unless its steps say otherwise.

| Category | ID | Test Case | Test Data | Priority | Expected Result | Result |
|---|---|---|---|---|---|---|
| **Positive** | **Login-TC01**<br><sub>Req: Login 1<br>Assignment: TC1<br>[Automated](../features/login.feature)</sub> | **Valid login**<br>1. Enter the username and password.<br>2. Tap Login. | username = bod@example.com<br>password = correct password | P0 | • Products screen is shown. | Pass |
|  | **Login-TC03**<br><sub>Req: Login 9</sub> | **Log out**<br>1. Log in.<br>2. Open Menu > Log Out.<br>3. Tap LOGOUT in the dialog. | username = bod@example.com | P0 | • A dialog asks to confirm.<br>• Login screen is shown, with empty fields. | Pass |
|  | **Login-TC04**<br><sub>Req: Login 9, Checkout 3</sub> | **Login is required again after logging out**<br>1. Log in and add the product to the cart.<br>2. Log out.<br>3. Open the cart and tap Proceed To Checkout.<br>4. Log in again. | username = bod@example.com<br>product = Sauce Labs Backpack<br>quantity = 1 | P1 | • Login is shown first.<br>• After login, the address screen is shown. | Pass<br><sub>The cart was kept after logging out.</sub> |
|  | **Login-TC05**<br><sub>Req: Login 7</sub> | **Password is hidden while typing**<br>1. Type the password. | password = any value | P1 | • The field shows dots, not the characters. | Pass |
|  | **Login-TC02**<br><sub>Req: Login 8</sub> | **Tap a username to fill in the fields**<br>1. Tap the username in the list.<br>2. Tap Login. | bod@example.com in the Usernames list | P2 | • Username and password are filled in.<br>• Products screen is shown. | Pass |
| **Negative** | **Login-TC07**<br><sub>Req: Login 4<br>Assignment: TC3<br>[Automated](../features/login.feature)</sub> | **Locked-out user**<br>1. Enter the username and password.<br>2. Tap Login. | username = alice@example.com<br>password = correct password | P0 | • "Sorry this user has been locked out." is shown.<br>• User stays on Login. | Pass |
|  | **Login-TC09**<br><sub>Req: Login 5</sub> | **Wrong password**<br>1. Enter the username and password.<br>2. Tap Login. | username = bod@example.com<br>password = `wrongpass` | P0 | • Login is refused with an error. | **Fail**<br>[BUG-02](#bug-02-p0login-login-accepts-a-wrong-password-and-unknown-users) |
|  | **Login-TC06**<br><sub>Req: Login 2<br>Assignment: TC2<br>[Automated](../features/login.feature)</sub> | **Empty username**<br>1. Enter only the password.<br>2. Tap Login. | username = *(empty)*<br>password = correct password | P1 | • "Username is required" is shown.<br>• User stays on Login. | Pass |
|  | **Login-TC08**<br><sub>Req: Login 3<br>[Automated](../features/login.feature)</sub> | **Empty password**<br>1. Enter only the username.<br>2. Tap Login. | username = bod@example.com<br>password = *(empty)* | P1 | • "Enter Password" is shown.<br>• User stays on Login. | Pass |
|  | **Login-TC10**<br><sub>Req: Login 5</sub> | **Unknown username**<br>1. Enter the username and password.<br>2. Tap Login. | username = nobody@example.com<br>password = any value | P1 | • Login is refused with an error. | **Fail**<br>[BUG-02](#bug-02-p0login-login-accepts-a-wrong-password-and-unknown-users) |
|  | **Login-TC11**<br><sub>Req: Login 2</sub> | **Both fields empty**<br>1. Leave both fields empty.<br>2. Tap Login. | username = *(empty)*<br>password = *(empty)* | P2 | • "Username is required" is shown.<br>• User stays on Login. | Pass<br><sub>Only the username error is shown.</sub> |
| **Edge** | **Login-TC12**<br><sub>Req: Login 2</sub> | **Username with only spaces**<br>1. Enter the username and password.<br>2. Tap Login. | username = 3 spaces<br>password = correct password | P2 | • "Username is required" is shown. | Pass |
|  | **Login-TC13**<br><sub>Req: Login 8, Login 4</sub> | **Tap the locked-out username**<br>1. Tap the username in the list.<br>2. Tap Login. | alice@example.com in the Usernames list | P2 | • `alice@example.com` and the password are filled in.<br>• "Sorry this user has been locked out." is shown. | **Fail**<br>[BUG-12](#bug-12-p2login-tapping-the-locked-out-user-fills-in-the-wrong-username)<br><sub>The message is shown only because of BUG-07.</sub> |
|  | **Login-TC14**<br><sub>Req: Login 9</sub> | **Cancel the logout**<br>1. Log in.<br>2. Open Menu > Log Out.<br>3. Tap CANCEL in the dialog. | username = bod@example.com | P2 | • User stays logged in.<br>• The menu still shows Log Out. | Pass |
|  | **Login-TC15**<br><sub>Req: Login 5</sub> | **Symbols and very long input**<br>1. Enter the value in both fields.<br>2. Tap Login.<br>3. Repeat for each value. | both fields = `=+<>!#$%&*()`, then `' OR '1'='1`, then 300 letters | P2 | • Login is refused with an error.<br>• The app does not crash or freeze. | **Fail**<br>[BUG-02](#bug-02-p0login-login-accepts-a-wrong-password-and-unknown-users)<br><sub>No crash, but all 3 were logged in.</sub> |
|  | **Login-TC16**<br><sub>Req: Login 6</sub> | **Username that only contains the locked-out username**<br>1. Enter the username and password.<br>2. Tap Login. | username = `xalice@example.com`<br>password = correct password | P2 | • The username is treated as unknown.<br>• The locked-out message is not shown. | **Fail**<br>[BUG-07](#bug-07-p2login-locked-out-check-blocks-similar-usernames-and-can-be-passed-with-capital-letters) |
|  | **Login-TC17**<br><sub>Req: Login 2</sub> | **Old error is cleared on the next attempt**<br>1. Tap Login with both fields empty.<br>2. Enter the username and password.<br>3. Tap Login. | attempt 1: both fields = *(empty)*<br>attempt 2: username = alice@example.com, password = correct password | P2 | • "Username is required" is no longer shown. | **Fail**<br>[BUG-08](#bug-08-p2login-username-is-required-stays-after-a-username-is-entered) |
|  | **Login-TC19**<br><sub>Req: Login 4, Login 6</sub> | **Locked-out username in capital letters**<br>1. Enter the username and password.<br>2. Tap Login. | username = `ALICE@example.com`<br>password = correct password | P2 | • "Sorry this user has been locked out." is shown.<br>• User stays on Login. | **Fail**<br>[BUG-07](#bug-07-p2login-locked-out-check-blocks-similar-usernames-and-can-be-passed-with-capital-letters)<br><sub>User was logged in.</sub> |
| **Error Scenario** | **Login-TC18**<br><sub>Req: Login 1</sub> | **Login while offline**<br>1. Turn on airplane mode.<br>2. Enter the username and password.<br>3. Tap Login. | username = bod@example.com<br>password = correct password<br>airplane mode on | P2 | • The app does not crash or freeze.<br>• If login fails, a clear message is shown. | Pass<br><sub>User was logged in.</sub> |

### Checkout

Each case starts logged in as the normal user (bod@example.com), with one product in the cart (Sauce Labs Backpack), unless its test data says otherwise.

| Category | ID | Test Case | Test Data | Priority | Expected Result | Result |
|---|---|---|---|---|---|---|
| **Positive** | **Checkout-TC01**<br><sub>Req: Checkout 1<br>Assignment: TC4<br>[Automated](../features/cart.feature)</sub> | **Add a product to the cart**<br>1. Open the product.<br>2. Tap Add to cart.<br>3. Open the cart. | empty cart<br>product = Sauce Labs Backpack<br>colour = default<br>quantity = 1 | P0 | • The cart badge shows 1.<br>• The cart shows the product name and price. | Pass |
|  | **Checkout-TC03**<br><sub>Req: Checkout 9<br>Assignment: B1<br>[Automated](../features/checkout.feature)</sub> | **Complete an order**<br>1. Enter the address and tap To Payment.<br>2. Enter the card and tap Review Order.<br>3. Tap Place Order. | valid address<br>valid card | P0 | • Checkout Complete is shown. | Pass |
|  | **Checkout-TC04**<br><sub>Req: Checkout 3</sub> | **Login required before checkout**<br>1. Start logged out.<br>2. Tap Proceed To Checkout.<br>3. Log in. | username = bod@example.com | P0 | • Login is shown first.<br>• After login, the address screen is shown. | Pass |
|  | **Checkout-TC05**<br><sub>Req: Checkout 5</sub> | **Required address fields only**<br>1. Enter the address.<br>2. Tap To Payment. | valid address, with Address Line 2 and State/Region = *(empty)* | P0 | • Payment screen is shown. | Pass |
|  | **Checkout-TC13**<br><sub>Req: Checkout 6</sub> | **Postcode with letters**<br>1. Tap Zip Code.<br>2. Type the zip code. | zip code = TR1 2AB, a UK postcode | P0 | • The postcode is accepted. | **Fail**<br>[BUG-05](#bug-05-p0checkout-zip-code-does-not-accept-letters) |
|  | **Checkout-TC16**<br><sub>Req: Checkout 8</sub> | **Card number is hidden on review**<br>1. Go to the review screen.<br>2. Look at the card number. | valid card | P0 | • Only the last 4 digits are shown. | **Fail**<br>[BUG-04](#bug-04-p0checkout-full-card-number-is-shown-on-the-review-screen) |
|  | **Checkout-TC02**<br><sub>Req: Checkout 1</sub> | **Add a product with a chosen colour and quantity**<br>1. Open the product.<br>2. Choose the colour and the quantity.<br>3. Tap Add to cart and open the cart. | empty cart<br>product = Sauce Labs Backpack<br>colour = blue<br>quantity = 3 | P1 | • The cart shows the blue colour and quantity 3.<br>• Total is $89.97 for 3 items. | Pass |
|  | **Checkout-TC06**<br><sub>Req: Checkout 8</sub> | **Chosen colour and quantity on the review screen**<br>1. Add the product and start checkout.<br>2. Enter the address and the card.<br>3. Look at the review screen. | product = Sauce Labs Backpack<br>colour = blue<br>quantity = 3<br>valid address<br>valid card | P1 | • The product is shown in blue.<br>• 3 items are shown.<br>• Total is $95.96, including $5.99 delivery. | Pass |
|  | **Checkout-TC15**<br><sub>Req: Checkout 9</sub> | **Cart is empty after the order**<br>1. Place an order.<br>2. On Checkout Complete, open the cart. | valid address<br>valid card | P1 | • The cart is empty. | **Fail**<br>[BUG-06](#bug-06-p1checkout-cart-still-holds-the-order-on-the-checkout-complete-screen) |
|  | **Checkout-TC17**<br><sub>Req: Checkout 8</sub> | **Total with 2 products**<br>1. Add both products to the cart.<br>2. Go to the review screen. | 2 different products at $29.99 each | P1 | • 2 items are shown.<br>• Total is $65.97, including $5.99 delivery. | Pass |
|  | **Checkout-TC19**<br><sub>Req: Checkout 1</sub> | **Change the quantity in the cart**<br>1. Tap plus once.<br>2. Tap minus until the quantity is 0. | product = Sauce Labs Backpack<br>quantity in cart = 3 | P1 | • After plus: 4 items, total $119.96.<br>• At 0: "No Items" is shown. | Pass |
|  | **Checkout-TC27**<br><sub>Req: Checkout 8</sub> | **Address is correct on the review screen**<br>1. Enter the address and the card.<br>2. Look at the address on the review screen. | valid address<br>valid card | P1 | • The name, street, city, zip code and country are the same as entered. | Pass |
| **Negative** | **Checkout-TC07**<br><sub>Req: Checkout 4<br>Assignment: TC5<br>[Automated](../features/checkout.feature)</sub> | **Empty address**<br>1. Leave the address fields empty.<br>2. Tap To Payment. | all address fields = *(empty)* | P1 | • Red error that names the field, on each of the 5 required fields.<br>• User stays on the address screen. | **Fail**<br>[BUG-10](#bug-10-p2checkout-error-messages-for-zip-code-and-country-are-incomplete)<br><sub>The Zip Code and Country messages are incomplete. TC5 checks that each error is shown, not its wording.</sub> |
|  | **Checkout-TC08**<br><sub>Req: Checkout 7</sub> | **Incomplete card number**<br>1. Enter the card.<br>2. Tap Review Order. | valid card, except<br>card number = 4111 | P1 | • Card number error is shown. | **Fail**<br>[BUG-03](#bug-03-p1checkout-payment-accepts-incomplete-and-expired-cards) |
|  | **Checkout-TC09**<br><sub>Req: Checkout 7</sub> | **Expired card**<br>1. Enter the card.<br>2. Tap Review Order. | valid card, except<br>expiration date = 01/20 | P1 | • Expiration date error is shown. | **Fail**<br>[BUG-03](#bug-03-p1checkout-payment-accepts-incomplete-and-expired-cards) |
|  | **Checkout-TC10**<br><sub>Req: Checkout 4</sub> | **Each required address field empty on its own**<br>1. Enter the address.<br>2. Tap To Payment.<br>3. Repeat for each of the 5 required fields. | valid address, except<br>one required field = *(empty)* | P1 | • Red error on the empty field only.<br>• User stays on the address screen. | Pass |
|  | **Checkout-TC11**<br><sub>Req: Checkout 7</sub> | **Empty payment fields**<br>1. Enter a valid address and tap To Payment.<br>2. Leave the card fields empty.<br>3. Tap Review Order. | all card fields = *(empty)* | P1 | • "Value looks invalid." is shown on each of the 4 fields.<br>• User stays on the payment screen. | **Fail**<br>[BUG-11](#bug-11-p2checkout-card-number-shows-no-error-message-when-it-is-empty)<br><sub>Card Number turns red but shows no message.</sub> |
|  | **Checkout-TC12**<br><sub>Req: Checkout 7</sub> | **2-digit security code**<br>1. Enter the card.<br>2. Tap Review Order. | valid card, except<br>security code = 12 | P1 | • Security code error is shown. | **Fail**<br>[BUG-03](#bug-03-p1checkout-payment-accepts-incomplete-and-expired-cards) |
| **Edge** | **Checkout-TC14**<br><sub>Req: Checkout 2</sub> | **Empty cart**<br>1. Remove the product from the cart. | cart with 1 product | P1 | • "No Items" is shown.<br>• There is no Proceed To Checkout button. | Pass |
|  | **Checkout-TC18**<br><sub>Req: Checkout 1</sub> | **Quantity 0 cannot be added**<br>1. Open a product.<br>2. Tap minus once. | empty cart<br>quantity = 0 | P2 | • Quantity shows 0.<br>• Add to cart is disabled. | Pass |
|  | **Checkout-TC20**<br><sub>Req: Checkout 4</sub> | **Spaces only in required address fields**<br>1. Enter the address.<br>2. Tap To Payment. | Full Name = 3 spaces, rest valid. Then all 5 required fields = 3 spaces | P2 | • Red error on each field that holds only spaces.<br>• User stays on the address screen. | Pass |
|  | **Checkout-TC21**<br><sub>Req: Checkout 4</sub> | **Name and address with symbols**<br>1. Enter the address.<br>2. Tap To Payment. | Full Name = `Zoe O'Brien-Smith`<br>Address Line 1 = `Apt #4, 1 High St.`<br>rest valid | P2 | • The address is accepted.<br>• Payment screen is shown. | Pass |
| **Error Scenario** | **Checkout-TC24**<br><sub>Req: Checkout 9</sub> | **Place Order tapped twice quickly**<br>1. Go to the review screen.<br>2. Double-tap Place Order. | valid address<br>valid card | P1 | • Checkout Complete is shown once.<br>• The app does not crash or freeze. | Pass<br><sub>The app has no order history, so a second order cannot be ruled out.</sub> |
|  | **Checkout-TC25**<br><sub>Req: Checkout 9</sub> | **Back button after the order is placed**<br>1. Place an order.<br>2. On Checkout Complete, press the phone's Back button. | valid address<br>valid card | P1 | • The review screen is not shown again.<br>• The same order cannot be placed again. | **Fail**<br>[BUG-09](#bug-09-p1checkout-back-from-checkout-complete-returns-to-the-review-screen-and-the-order-can-be-placed-again) |
|  | **Checkout-TC22**<br><sub>Req: Checkout 7</sub> | **App in background during payment**<br>1. Enter the card on the payment screen.<br>2. Put the app in the background for 60 seconds.<br>3. Open the app again. | valid card | P2 | • Payment screen is shown.<br>• The details are kept. | Pass |
|  | **Checkout-TC23**<br><sub>Req: Checkout 1</sub> | **App closed and opened again during checkout**<br>1. Add a product and go to the address screen.<br>2. Fill in the address.<br>3. Close the app completely.<br>4. Open the app again. | username = bod@example.com<br>valid address | P2 | • The app opens without a crash.<br>• The user can start checkout again. | Pass<br><sub>The cart was emptied and the user was logged out. See the product owner questions.</sub> |
|  | **Checkout-TC26**<br><sub>Req: Checkout 4</sub> | **Phone rotated on the address screen**<br>1. Fill in the address.<br>2. Rotate the phone to landscape, then back. | valid address | P2 | • The entered values are kept. | Pass<br><sub>The app stays in portrait.</sub> |

### Not Covered

These were left out on purpose, to keep to Login and Checkout.

- **Products catalogue.** It was explored but no test cases were designed for it. BUG-01 was found there, and sorting by price is automated as B2.
- **Cart navigation.** Go Shopping, and the cart icon on each screen.
- **Billing address option** on the payment screen.
- **Less common checkout paths.** The Back button on the address and payment screens, the same product in two colours, and very large quantities.
- **Other devices.** Only one Android emulator was used. iOS and tablets were not tested.

## 3. Bugs

| ID | Title | Area | Severity | Priority |
|---|---|---|---|---|
| [BUG-01](#bug-01-p0products-app-crashes-when-opening-products-at-some-positions-in-the-list) | App crashes when opening products at some positions in the list | Products | Critical | P0 |
| [BUG-02](#bug-02-p0login-login-accepts-a-wrong-password-and-unknown-users) | Login accepts a wrong password and unknown users | Login | Critical | P0 |
| [BUG-03](#bug-03-p1checkout-payment-accepts-incomplete-and-expired-cards) | Payment accepts incomplete and expired cards | Checkout | High | P1 |
| [BUG-04](#bug-04-p0checkout-full-card-number-is-shown-on-the-review-screen) | Full card number is shown on the review screen | Checkout | High | P0 |
| [BUG-05](#bug-05-p0checkout-zip-code-does-not-accept-letters) | Zip Code does not accept letters | Checkout | High | P0 |
| [BUG-06](#bug-06-p1checkout-cart-still-holds-the-order-on-the-checkout-complete-screen) | Cart still holds the order on the Checkout Complete screen | Checkout | Medium | P1 |
| [BUG-07](#bug-07-p2login-locked-out-check-blocks-similar-usernames-and-can-be-passed-with-capital-letters) | Locked-out check blocks similar usernames and can be passed with capital letters | Login | Medium | P2 |
| [BUG-08](#bug-08-p2login-username-is-required-stays-after-a-username-is-entered) | "Username is required" stays after a username is entered | Login | Low | P2 |
| [BUG-09](#bug-09-p1checkout-back-from-checkout-complete-returns-to-the-review-screen-and-the-order-can-be-placed-again) | Back from Checkout Complete returns to the review screen, and the order can be placed again | Checkout | Medium | P1 |
| [BUG-10](#bug-10-p2checkout-error-messages-for-zip-code-and-country-are-incomplete) | Error messages for Zip Code and Country are incomplete | Checkout | Low | P2 |
| [BUG-11](#bug-11-p2checkout-card-number-shows-no-error-message-when-it-is-empty) | Card Number shows no error message when it is empty | Checkout | Low | P2 |
| [BUG-12](#bug-12-p2login-tapping-the-locked-out-user-fills-in-the-wrong-username) | Tapping the locked-out user fills in the wrong username | Login | Low | P2 |

### BUG-01: [P0][Products] App crashes when opening products at some positions in the list

| Severity | Priority | Area | Reproducibility | Found By |
|---|---|---|---|---|
| Critical | P0 | Products | Always, 3 of 3 | Exploratory testing |

**Environment:** App 2.2.0, Android 17 emulator (Pixel 10 Pro XL)  
**Impact:** Customers cannot view or buy most products, and the cart is lost.

**Steps to Reproduce**
1. Open the app and stay on the Products screen.
2. Tap the picture of the 2nd product, Sauce Labs Backpack (green).

**Expected:** The product screen opens.
**Actual:** The app closes. The cart is lost when the app is opened again.

**Notes:** The cause is the position, not the product. Products 1, 3, 4, 5 and 6 open. Every product tested from the 7th onwards crashes, for example Sauce Labs Bike Light. Sauce Labs Onesie crashes at position 19, but opens when the list is sorted by price and it is first. The log shows a `NullPointerException` at position 2 and, for later positions, `ArrayIndexOutOfBoundsException: length=6`, both in `ProductCatalogFragment`.

<img src="screenshots/bug-01-crash.png" alt="App keeps stopping" width="240">

### BUG-02: [P0][Login] Login accepts a wrong password and unknown users

| Severity | Priority | Area | Reproducibility | Found By |
|---|---|---|---|---|
| Critical | P0 | Login | Always, 3 of 3 | Login-TC09, Login-TC10, Login-TC15 |

**Environment:** App 2.2.0, Android 17 emulator (Pixel 10 Pro XL)  
**Impact:** Anyone can log in to any account without knowing the password.

**Steps to Reproduce**
1. Open Menu > Log In.
2. Enter bod@example.com and the password `wrongpass`.
3. Tap Login.

**Expected:** Login is refused with an error.
**Actual:** The user is logged in. The same happens with nobody@example.com and any password, and with symbols such as `=+<>!#$%&*()`, `' OR '1'='1` or 300 letters as the username and password.

| Wrong password entered | Logged in |
|---|---|
| <img src="screenshots/bug-02-wrong-password-entered.png" alt="Login" width="240"> | <img src="screenshots/bug-02-logged-in.png" alt="Products" width="240"> |

### BUG-03: [P1][Checkout] Payment accepts incomplete and expired cards

| Severity | Priority | Area | Reproducibility | Found By |
|---|---|---|---|---|
| High | P1 | Checkout | Always, 3 of 3 | Checkout-TC08, Checkout-TC09, Checkout-TC12 |

**Environment:** App 2.2.0, Android 17 emulator (Pixel 10 Pro XL)  
**Impact:** Orders are placed with payment details that cannot be charged.

**Steps to Reproduce**
1. Add a product, log in and enter a valid address.
2. Enter card number `4111`, expiration date `01/20` and security code `12`.
3. Tap Review Order, then Place Order.

**Expected:** "Value looks invalid." is shown on the 3 fields.
**Actual:** The order is completed. Each wrong value is also accepted on its own.

| Invalid card entered | Accepted on the review screen |
|---|---|
| <img src="screenshots/bug-03-invalid-card-entered.png" alt="Payment" width="240"> | <img src="screenshots/bug-03-invalid-card-accepted.png" alt="Review" width="240"> |

### BUG-04: [P0][Checkout] Full card number is shown on the review screen

| Severity | Priority | Area | Reproducibility | Found By |
|---|---|---|---|---|
| High | P0 | Checkout | Always, 3 of 3 | Checkout-TC16 |

**Environment:** App 2.2.0, Android 17 emulator (Pixel 10 Pro XL)  
**Impact:** The full card number can be read by anyone who sees the screen or a screenshot of it. Nothing stops working, but card data must not be shown, so it is fixed first.

**Steps to Reproduce**
1. Check out with card number 4111 1111 1111 1111.
2. Look at Payment Method on the review screen.

**Expected:** Only the last 4 digits are shown.
**Actual:** All 16 digits are shown.

<img src="screenshots/bug-04-full-card-number.png" alt="Review screen" width="240">

### BUG-05: [P0][Checkout] Zip Code does not accept letters

| Severity | Priority | Area | Reproducibility | Found By |
|---|---|---|---|---|
| High | P0 | Checkout | Always, 3 of 3 | Checkout-TC13 |

**Environment:** App 2.2.0, Android 17 emulator (Pixel 10 Pro XL)  
**Impact:** Customers in countries with letters in the postcode, such as the United Kingdom, cannot enter their address.

**Steps to Reproduce**
1. Go to the address screen.
2. Tap Zip Code and try to type the UK postcode TR1 2AB.

**Expected:** The postcode can be typed. The app's own example country is United Kingdom.
**Actual:** Only a number keyboard is shown, and letters are ignored. UK customers cannot enter their postcode.

<img src="screenshots/bug-05-zip-keyboard.png" alt="Number keyboard" width="240">

### BUG-06: [P1][Checkout] Cart still holds the order on the Checkout Complete screen

| Severity | Priority | Area | Reproducibility | Found By |
|---|---|---|---|---|
| Medium | P1 | Checkout | Always, 3 of 3 | Checkout-TC15 |

**Environment:** App 2.2.0, Android 17 emulator (Pixel 10 Pro XL)  
**Impact:** A customer can place the same order twice by mistake.

**Steps to Reproduce**
1. Complete an order.
2. On Checkout Complete, tap the cart icon instead of Continue Shopping.

**Expected:** The cart is empty.
**Actual:** The ordered product is still in the cart, and checkout can be started again, so a customer could order twice. The cart is emptied only after tapping Continue Shopping.

<img src="screenshots/bug-06-cart-after-order.png" alt="Cart after the order" width="240">

### BUG-07: [P2][Login] Locked-out check blocks similar usernames and can be passed with capital letters

| Severity | Priority | Area | Reproducibility | Found By |
|---|---|---|---|---|
| Medium | P2 | Login | Always, 3 of 3 | Login-TC16, Login-TC19 |

**Environment:** App 2.2.0, Android 17 emulator (Pixel 10 Pro XL)  
**Impact:** A customer whose username contains a locked-out username cannot log in. A locked-out user can log in by typing a capital letter.

**Steps to Reproduce**
1. Open Menu > Log In.
2. Enter `xalice@example.com` and the valid password.
3. Tap Login.

**Expected:** The username is treated as unknown, because it is not alice@example.com.
**Actual:** "Sorry this user has been locked out." is shown.

**Notes:** The same happens with `alice@example.comx`. The check also depends on capital letters: `ALICE@example.com` is logged in, although it is the locked-out account (Login-TC19).

<img src="screenshots/bug-07-locked-out-partial-match.png" alt="Locked-out message for a different username" width="240">

### BUG-08: [P2][Login] "Username is required" stays after a username is entered

| Severity | Priority | Area | Reproducibility | Found By |
|---|---|---|---|---|
| Low | P2 | Login | Always, 3 of 3 | Login-TC17 |

**Environment:** App 2.2.0, Android 17 emulator (Pixel 10 Pro XL)  
**Impact:** The screen shows an error that no longer applies, which can confuse the user.

**Steps to Reproduce**
1. Open Menu > Log In.
2. Tap Login with both fields empty.
3. Enter `alice@example.com` (the locked-out user) and the valid password.
4. Tap Login.

**Expected:** "Username is required" disappears once a username is entered.
**Actual:** It stays under the filled-in username, next to the locked-out message.

<img src="screenshots/bug-08-old-error-stays.png" alt="Old error next to a filled-in username" width="240">

### BUG-09: [P1][Checkout] Back from Checkout Complete returns to the review screen, and the order can be placed again

| Severity | Priority | Area | Reproducibility | Found By |
|---|---|---|---|---|
| Medium | P1 | Checkout | Always, 3 of 3 | Checkout-TC25 |

**Environment:** App 2.2.0, Android 17 emulator (Pixel 10 Pro XL)  
**Impact:** A customer who presses Back after ordering can place the same order a second time.

**Steps to Reproduce**
1. Add a product, go through checkout and tap Place Order.
2. On Checkout Complete, press the phone's Back button.
3. Tap Place Order.

**Expected:** Back leaves checkout, for example to the Products screen. The order that was just placed cannot be placed again.
**Actual:** The review screen is shown again with the same order and the Place Order button. Tapping it shows Checkout Complete a second time.

<img src="screenshots/bug-09-checkout-complete.png" alt="Checkout Complete" width="240"> <img src="screenshots/bug-09-back-on-review.png" alt="Review screen after Back" width="240">

### BUG-10: [P2][Checkout] Error messages for Zip Code and Country are incomplete

| Severity | Priority | Area | Reproducibility | Found By |
|---|---|---|---|---|
| Low | P2 | Checkout | Always, 3 of 3 | Checkout-TC07 |

**Environment:** App 2.2.0, Android 17 emulator (Pixel 10 Pro XL)  
**Impact:** The customer is not told what to enter. Nothing is blocked, because the field is still marked in red.

**Steps to Reproduce**
1. Add a product, proceed to checkout and log in.
2. On the address screen, leave every field empty and tap To Payment.
3. Read the error message under each required field.

**Expected:** Each message is a full sentence that names the field, like "Please provide your city."
**Actual:** Zip Code shows "Please provide your zip" and Country shows "Please provide your". The other three messages are complete.

<img src="screenshots/bug-10-address-messages.png" alt="Incomplete error messages under Zip Code and Country" width="240">

### BUG-11: [P2][Checkout] Card Number shows no error message when it is empty

| Severity | Priority | Area | Reproducibility | Found By |
|---|---|---|---|---|
| Low | P2 | Checkout | Always, 3 of 3 | Checkout-TC11 |

**Environment:** App 2.2.0, Android 17 emulator (Pixel 10 Pro XL)  
**Impact:** The customer sees a red field but is not told what is wrong with it. Nothing is blocked, because the order cannot continue.

**Steps to Reproduce**
1. Add a product, proceed to checkout, log in and enter a valid address.
2. On the payment screen, leave every field empty and tap Review Order.
3. Read the error message under each field.

**Expected:** "Value looks invalid." is shown under each of the 4 fields.
**Actual:** Full Name, Expiration Date and Security Code show the message. Card Number turns red and shows the error icon, but no message.

<img src="screenshots/bug-11-card-number-no-message.png" alt="No error message under Card Number" width="240">

### BUG-12: [P2][Login] Tapping the locked-out user fills in the wrong username

| Severity | Priority | Area | Reproducibility | Found By |
|---|---|---|---|---|
| Low | P2 | Login | Always, 3 of 3 | Login-TC13 |

**Environment:** App 2.2.0, Android 17 emulator (Pixel 10 Pro XL)  
**Impact:** The username that is filled in is not a real account. The user is still refused, but only because of BUG-07.

**Steps to Reproduce**
1. Open Menu > Log In.
2. Tap alice@example.com (locked out) in the Usernames list.
3. Read the Username field.

**Expected:** The Username field shows `alice@example.com`.
**Actual:** It shows `alice@example.com (locked out)`. The note from the list is filled in as part of the username.

<img src="screenshots/bug-12-username-with-label.png" alt="Username field filled in with the locked out note" width="240">

### Observations

These are not reported as bugs, because they look intended in a demo app.

- **Sample usernames and the password are shown on the Login screen.** The screen text says they are there to be used. In a real app this would be a critical security issue.
- **visual@example.com is a third account that the assignment does not list.** It logs in, but the Products screen then shows wrong pictures and prices that change on every login, for example $12.34 instead of $29.99 for the Sauce Labs Backpack. It looks like an account made for visual testing, so it was not used in the test cases.

## 4. API Test Cases (Design)

Login and checkout do not seem to call a backend in this app: logging in and placing an order both work in airplane mode. These are the cases I would run if they did. The endpoints are assumed.

| ID | Request | Test Case | Expected Result |
|---|---|---|---|
| **API-TC01** | `POST /login` | Valid username and password | 200 and a token |
| **API-TC02** | `POST /login` | Wrong password | 401, no token |
| **API-TC03** | `POST /login` | Locked-out account | 403 and the locked-out message |
| **API-TC04** | `POST /login` | Empty username | 400, "Username is required" |
| **API-TC05** | `POST /orders` | Valid address and card | 201 and an order ID |
| **API-TC06** | `POST /orders` | Required address field missing | 400, no order is created |
