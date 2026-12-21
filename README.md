# Senior QA Mobile take-home assignment

Manual test design and UI automation for the **Sauce Labs My Demo App** (Android, version 2.2.0).

| Part | What | Where |
|---|---|---|
| A | Requirements, 44 test cases and 11 bug reports for Login and Checkout | [docs/part-a.pdf](docs/part-a.pdf) ([Markdown](docs/part-a.md)) |
| B | Automated tests: TC1 to TC5, both bonus scenarios and 2 extras | This repository |

## Contents

1. [The app](#the-app)
2. [Framework](#framework)
3. [Folder structure](#folder-structure)
4. [Test cases covered](#test-cases-covered)
5. [Setup](#setup)
6. [Run the tests](#run-the-tests)
7. [Test report](#test-report)
8. [How it is built](#how-it-is-built)
9. [iOS and CI](#ios-and-ci)
10. [Notes and limits](#notes-and-limits)

## The app

A demo shop. The tests cover logging in, adding a product to the cart, and checking out.

<table>
  <tr>
    <td align="center" valign="top"><img src="docs/screenshots/app-products.png" width="170"><br><sub>Products</sub></td>
    <td align="center" valign="top"><img src="docs/screenshots/app-login.png" width="170"><br><sub>Login</sub></td>
    <td align="center" valign="top"><img src="docs/screenshots/app-cart.png" width="170"><br><sub>Cart</sub></td>
    <td align="center" valign="top"><img src="docs/screenshots/app-address-errors.png" width="170"><br><sub>Checkout: address errors (TC5)</sub></td>
    <td align="center" valign="top"><img src="docs/screenshots/app-complete.png" width="170"><br><sub>Checkout Complete (B1)</sub></td>
  </tr>
</table>

## Framework

| Tool | Version | Used for |
|---|---|---|
| Python | 3.13 | Language |
| Behave | 1.3.3 | Scenarios written in Gherkin (Given / When / Then) |
| Appium | 4.1.0 | Controls the app on the device |
| UiAutomator2 driver | 10.8.6 | Appium's Android driver |
| Appium Python Client | 6.7.8 | Connects the tests to Appium |
| behave-html-pretty-formatter | 1.17 | The simple HTML test report |
| Allure | 2.16.2 (allure-behave) | Optional report with a video of each scenario |

The design is the page object model: scenarios call steps, steps call pages, and only the pages know the locators.

## Folder structure

```
features/                Scenarios, one file per feature
  login.feature
  products.feature
  cart.feature
  checkout.feature
  steps/                 Step definitions: connect each sentence to a page
  environment.py         Hooks: start the app, record it, screenshot a failed step
pages/                   Page objects, three files per feature
  login_page.py          Actions, shared by both platforms
  login_page_adr.py      Android locators
  login_page_ios.py      iOS locators
  app_pages.py           Builds the Android or iOS pages for a scenario
core/                    Shared by every page
  base_page.py           Wait, click, type, read text
  android_page.py        Android locator helpers and scrolling
  ios_page.py            iOS locator helpers and scrolling
  driver.py              Starts the Appium session
config/
  capabilities.json      Device settings for Android and iOS
  test_data.json         Address and card used in checkout
  settings.py            Reads .env and the two files above
docs/                    Part A, screenshots, sample test report
.env.example             Copy to .env and add the passwords (not in Git)
azure-pipelines.yml      CI file
```

## Test cases covered

9 scenarios, all passing on Android.

| ID | Scenario | Feature file | Part A case | Priority |
|---|---|---|---|---|
| TC1 | Valid user can log in | `login.feature` | Login-TC01 | P0 |
| TC2 | Username is required | `login.feature` | Login-TC06 | P1 |
| TC3 | Locked-out user cannot log in | `login.feature` | Login-TC07 | P0 |
| Extra | Password is required | `login.feature` | Login-TC08 | P1 |
| TC4 | Add a product to the cart | `cart.feature` | Checkout-TC01 | P0 |
| TC5 | Required address fields cannot be empty | `checkout.feature` | Checkout-TC07 | P1 |
| B1 (bonus) | Complete an order, up to Checkout Complete | `checkout.feature` | Checkout-TC03 | P0 |
| B2 (bonus) | Sort products by price, ascending | `products.feature` | | P2 |
| Extra | Sort products by price, descending | `products.feature` | | P2 |

The priorities are explained in Part A, section 2.

## Setup

For macOS. You need Android Studio with an emulator, Node.js and Python 3.13.

```bash
brew install node python@3.13

python3.13 -m venv .venv
.venv/bin/pip install -r requirements.txt

npm install
npm run setup:android

cp .env.example .env
```

Then fill in `.env`:

| Variable | Value |
|---|---|
| `NORMAL_PASSWORD`, `LOCKED_PASSWORD` | The passwords given in the assignment |
| `APP_PATH` | Full path to `Test_App.apk`. Leave empty if the app is already installed |
| `DEVICE_UDID` | Only when more than one device is connected. `adb devices` lists them |

No password is stored in the code. `.env` is ignored by Git.

## Run the tests

1. Start the emulator. Use a standard system image, not a "16 KB Page Size" one.
2. Start Appium in one terminal:

   ```bash
   export ANDROID_HOME="$HOME/Library/Android/sdk"
   export JAVA_HOME="/Applications/Android Studio.app/Contents/jbr/Contents/Home"
   npm run appium
   ```

3. Run the tests in a second terminal:

   ```bash
   .venv/bin/behave
   ```

To run part of the suite, use a tag:

| Command | Runs |
|---|---|
| `.venv/bin/behave --tags=@TC1` | One scenario, by its ID in the assignment (`@TC1` to `@TC5`, `@B1`, `@B2`) |
| `.venv/bin/behave --tags=@Login-TC06` | One scenario, by its test case ID in Part A |
| `.venv/bin/behave --tags=@login` | One feature: `@login`, `@products`, `@cart`, `@checkout` |
| `.venv/bin/behave --tags=@P0` | One priority: `@P0`, `@P1`, `@P2` |
| `.venv/bin/behave --tags=@smoke` | One suite, see below |

| Suite | Tag | Scenarios | Run when |
|---|---|---|---|
| Smoke | `@smoke` | TC1 | Every build |
| End to end | `@e2e` | B1 | After smoke passes, or before a release |
| Regression | `@regression` | All 9 | Nightly, or before a release |

Each scenario starts with the app's data cleared, so the scenarios can run in any order.

## Test report

Every run writes `reports/report.html`.

<img src="docs/screenshots/report-html.png" width="760">

| Output | Location |
|---|---|
| HTML report | `reports/report.html` |
| Log | `reports/test.log` |
| JUnit files for CI | `reports/junit` |
| Screen recording of each scenario | `reports/videos` |
| Screenshot of each failed step | `reports/screenshots` |

The `reports` folder is not in Git. A sample from a full run (9 of 9 passed, 21 December 2026) is in [docs/sample-report](docs/sample-report). Download `report.html` and open it in a browser.

**Allure (optional).** It shows the same results with the recording and the failure screenshot attached to each scenario.

```bash
brew install allure
allure generate reports/allure-results --clean --single-file -o reports/allure-report
open reports/allure-report/index.html
```

Set `RECORD_VIDEO=false` in `.env` to run without recordings.

## How it is built

**One step, from scenario to screen.** Example: `When I log in as the normal user`.

1. `environment.py` has started the app and built the pages for the platform.
2. Behave finds the step in `features/steps/login_steps.py`.
3. The step reads the user from `.env` and calls `context.pages.login.log_in(...)`.
4. `log_in` is in `pages/login_page.py`. Its locators are in `pages/login_page_adr.py`.
5. `core/base_page.py` waits for each element, then types or taps.

When a locator changes, only the `_adr.py` or `_ios.py` file changes.

**Waits.** Every action waits for its element first (up to 15 seconds). There are no fixed sleeps.

**Locators.** The Android pages use resource IDs. The app's accessibility labels are long sentences and some repeat, so they are not used. No locator needed XPath. Three small helpers in `core/android_page.py` keep the page files short:

| Helper | Finds an element by |
|---|---|
| `by_resource_id("nameET")` | Resource ID |
| `by_text("Log In")` | Exact visible text |
| `by_resource_id_and_text("productTV", "Products")` | ID and text together, where two screens reuse one ID |

**Test data.** Users come from `.env`. The address and card come from `config/test_data.json`.

## iOS and CI

**iOS.** The assignment provides the Android app only, so the tests were run on Android only. The project is ready for iOS: `PLATFORM=ios` in `.env` switches the device settings and the page files, with no change to scenarios or steps. The iOS page files (`pages/*_ios.py`) assume the iOS build uses the same identifiers as Android. They have not been run and need checking against a real iOS build.

**CI.** `azure-pipelines.yml` installs the project, starts an emulator, runs the tests and publishes the results. It has not been run: it needs an Azure DevOps project and the variables listed at the top of the file.

## Notes and limits

- **TC5** checks that each required field shows an error message and an error icon. It does not check the wording or the colour. Part A marks the same case (Checkout-TC07) as failed, because two of the messages are incomplete (BUG-10).
- **Emulator image.** On a "16 KB Page Size" system image, Android shows a compatibility pop-up over the app at every start, and the tests do not close it.
- **No automated API test.** Login and checkout do not call a backend in this app (login works in airplane mode). The API cases I would run are designed in [Part A, section 4](docs/part-a.md#4-api-test-cases-design).
- **Parallel runs** are not set up.
