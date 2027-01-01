# Test Report: Login and Checkout

**Status: Not ready for release.** 4 blockers are open.

## Test Environment

| Item | Details |
|---|---|
| App | Sauce Labs My Demo App 2.2.0 |
| Device | Pixel 10 Pro XL emulator, Android 17 (API 37) |
| Test Scope | Login and Checkout. iOS was not tested |
| Report Date | 31 December 2026 |

## Open Issues

**Blockers (4)**

- **[BUG-01](part-a.md#bug-01-p0products-app-crashes-when-opening-products-at-some-positions-in-the-list):** The app crashes when a customer opens most products.
- **[BUG-02](part-a.md#bug-02-p0login-login-accepts-an-invalid-username-or-password):** Anyone can log in to any account with a wrong password.
- **[BUG-04](part-a.md#bug-04-p0checkout-full-card-number-is-shown-on-the-order-review-screen):** The full card number is shown on the order review screen.
- **[BUG-05](part-a.md#bug-05-p0checkout-zip-code-does-not-accept-letters):** Customers in the UK cannot enter their postcode.

**Non-Blockers (8)**

- **[BUG-03](part-a.md#bug-03-p1checkout-payment-accepts-incomplete-and-expired-cards):** Expired and incomplete cards are accepted.
- **[BUG-06](part-a.md#bug-06-p1checkout-cart-still-holds-the-order-on-the-checkout-complete-screen):** The cart is still full after an order is placed.
- **[BUG-09](part-a.md#bug-09-p1checkout-back-from-checkout-complete-returns-to-the-order-review-screen-and-the-order-can-be-placed-again):** Pressing Back after an order lets the customer place the same order again.
- **[BUG-07](part-a.md#bug-07-p2login-locked-out-check-blocks-similar-usernames-and-can-be-passed-with-capital-letters):** Some usernames are wrongly treated as locked out, and a locked-out user can log in with capital letters.
- **[BUG-08](part-a.md#bug-08-p2login-username-is-required-stays-after-a-username-is-entered):** An old "Username is required" error stays on the screen.
- **[BUG-10](part-a.md#bug-10-p2checkout-error-messages-for-zip-code-and-country-are-incomplete):** The Zip Code and Country error messages are cut off.
- **[BUG-11](part-a.md#bug-11-p2checkout-card-number-shows-no-error-message-when-it-is-empty):** An empty Card Number field shows no error message.
- **[BUG-12](part-a.md#bug-12-p2login-tapping-the-locked-out-user-fills-in-the-wrong-username):** Tapping the locked-out user in the list fills in the wrong username.

**Open Question (1)**

- Which countries do we deliver to? BUG-05 is a blocker only if one of them uses letters in the postcode.

## Test Summary

| Testing | Run | Passed | Failed | Details |
|---|---|---|---|---|
| Manual test cases | 45 | 30 | 15 | [Test Document](part-a.pdf) |
| Automated scenarios | 9 | 9 | 0 | [Allure Report](sample-report/allure-report.html) |
