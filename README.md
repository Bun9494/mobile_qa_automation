# QA Mobile Take-home Assignment

Tests for Sauce Labs My Demo App for Android 2.2.0, written in Python with Behave and Appium.

- **Part A:** [requirements, test cases and bugs](docs/part-a.md)
- **Part B:** this project

## What is automated

| Scenario | File | Android | iOS |
|---|---|---|---|
| TC1 Valid login | `features/login.feature` | Yes | Written, not run |
| TC2 Empty username | `features/login.feature` | Yes | Written, not run |
| TC3 Locked-out user | `features/login.feature` | Yes | Written, not run |
| Login-TC08 Empty password (extra) | `features/login.feature` | Yes | Written, not run |
| TC4 Add to cart | `features/cart.feature` | Yes | Written, not run |
| TC5 Missing address | `features/checkout.feature` | Yes | Written, not run |
| B1 Full checkout (bonus) | `features/checkout.feature` | Yes | Written, not run |
| B2 Sort by price, ascending (bonus) | `features/products.feature` | Yes | Written, not run |
| B2 Sort by price, descending (extra) | `features/products.feature` | Yes | Written, not run |

## Setup (macOS)

You need Android Studio with an emulator, Node.js and Python 3.13.

```bash
brew install node python@3.13

python3.13 -m venv .venv
.venv/bin/pip install -r requirements.txt

npm install
npm run setup:android

cp .env.example .env
```

Open `.env` and fill in:

- `NORMAL_PASSWORD` and `LOCKED_PASSWORD`: the passwords are in the assignment.
- `APP_PATH`: the full path to `Test_App.apk`. Leave it empty if the app is already installed.
- `DEVICE_UDID`: only needed when more than one device is connected. `adb devices` lists them.

## Run the tests

1. Start the emulator. Use a standard system image, not a "16 KB Page Size" one (see Notes and limits).
2. In one terminal, start Appium:

   ```bash
   export ANDROID_HOME="$HOME/Library/Android/sdk"
   export JAVA_HOME="/Applications/Android Studio.app/Contents/jbr/Contents/Home"
   npm run appium
   ```

3. In a second terminal, run the tests:

   ```bash
   .venv/bin/behave                    # everything
   .venv/bin/behave --tags=@TC1        # one scenario, by its ID in the assignment
   .venv/bin/behave --tags=@Login-TC06 # one scenario, by its test case ID in Part A
   .venv/bin/behave --tags=@login      # one feature: @login, @cart, @checkout, @products
   .venv/bin/behave --tags=@P0         # by priority: @P0, @P1, @P2
   .venv/bin/behave --tags=@ios        # scenarios that support a platform: @android, @ios
   .venv/bin/behave --tags=@smoke      # one suite: @smoke (login), @e2e (full order), @regression (everything)
   ```

Each scenario starts with the app's data cleared, so they can run in any order.

### Suites

| Suite | Tag | Scenarios | Run when |
|---|---|---|---|
| Smoke | `@smoke` | TC1 (valid login) | Every build. A quick check that the app starts and a user can log in |
| End to end | `@e2e` | B1 (complete an order) | After smoke passes, or before a release. The full journey from login to order placed |
| Regression | `@regression` | All 9 | Nightly, or before a release |

Smoke is kept short on purpose, so the full order journey (B1) is in its own end-to-end suite and not in smoke. Negative cases (TC2, TC3, TC5, Login-TC08) and detailed checks (TC4, B2) are in regression.

## Test report

After a run, open `reports/report.html`. A log of each run is in `reports/test.log`. JUnit files for CI are in `reports/junit`, a screen recording of each scenario is in `reports/videos`, and a screenshot of each failed step is in `reports/screenshots`. Set `RECORD_VIDEO=false` in `.env` to run without recordings.

For the Allure report, install the Allure command-line tool once (`brew install allure`), then after a run:

```bash
allure generate reports/allure-results --clean --single-file -o reports/allure-report
open reports/allure-report/index.html
```

In Allure, each scenario has its screen recording attached, a failed step has its screenshot attached, and the tags can be used as filters. Delete `reports/allure-results` before a run to keep older runs out of the report.

The `reports` folder is not in Git. A sample of both reports from a full run (9 of 9 passed, 21 December 2026) is in `docs/sample-report`.

## Project layout

```
features/              Scenarios in plain English
  steps/               Connects each sentence to the pages
  environment.py       Starts, records and stops the app for each scenario
pages/                 One set of files per feature, for example:
  login_page.py        What the screen can do, on both platforms
  login_page_adr.py    Android locators
  login_page_ios.py    iOS locators
  app_pages.py         Builds the Android or iOS pages for a scenario
core/                  Used by every page
  context.py           Types for Behave's context, so the editor can jump to page methods
  driver.py            Starts the Appium session
  base_page.py         Find, tap, type and wait
  android_page.py      Android scrolling and locator helpers
  ios_page.py          The same for iOS
config/                Device settings, test data, and reading of .env
docs/                  Part A, screenshots and a sample test report
reports/               Created by each run, not in Git
```

## How a test runs

Example: `When I log in with the below account:`

1. `environment.py` starts the app before the scenario.
2. Behave finds the matching function in `features/steps/login_steps.py`.
3. The step gets the user's details from `.env` and calls `context.pages.login.log_in(...)`.
4. `app_pages.py` has already chosen `LoginPageAdr`, because `PLATFORM=android`.
5. `log_in` is in `login_page.py`. The locators it uses are in `login_page_adr.py`.
6. `base_page.py` waits for each element, then types or taps.

When a locator changes, only the `_adr` or `_ios` file changes. The steps never contain locators.

## Helpers

These are small functions of our own in `core/`. They are not part of Appium. Each one is used by at least one page.

**Locator helpers** build the locator pair Appium expects, so the page files stay short. For example, `by_resource_id("nameET")` returns `(AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/nameET")`. The package name comes from `config/capabilities.json`, so it is written in one place.

| Platform | Helper | Finds an element by |
|---|---|---|
| Android | `by_resource_id("nameET")` | Resource ID |
| Android | `by_text("Log In")` | Exact visible text (UiAutomator) |
| Android | `by_resource_id_and_text("productTV", "Products")` | Resource ID and text together, where screens reuse one ID |
| iOS | `by_accessibility_id("loginBtn")` | Accessibility ID |
| iOS | `by_text("Log In")` | Exact visible label (predicate) |
| iOS | `by_accessibility_id_and_text("productTV", "Products")` | Accessibility ID and text together (predicate) |

**Page actions** are shared by every page through `base_page.py`. Each one waits for the element first, so the tests have no fixed sleeps.

| Method | What it does |
|---|---|
| `wait_until_visible(locator)` | Waits until the element is on screen, up to 15 seconds |
| `click(locator)` | Waits until the element can be tapped, then taps it |
| `type_into(locator, value)` | Scrolls to the field, clears it, types, and hides the keyboard |
| `text_of(locator)` | Returns the element's text |
| `is_visible(locator)` | Returns true or false without failing the test |
| `title_is_visible()` | True when the page's `TITLE` element is shown |
| `scroll_to(locator)`, `scroll_to_top()` | Scrolling, written separately for Android and iOS |

**Choosing a locator.** The order is: a good accessibility ID, then a unique resource ID, then the platform's own search (UiAutomator on Android, predicate or class chain on iOS), and XPath last. On Android the accessibility labels are long sentences and some repeat, for example "Product Image" on every picture, so the Android pages use resource IDs. The iOS pages use accessibility IDs, on the assumption described under iOS support. No locator needed XPath.

## iOS support

The assignment provides the Android app only, so the tests were run on Android. The project is built so that iOS is a matter of configuration and locators, with no change to the scenarios or steps.

| Part | Status |
|---|---|
| Platform switch: `PLATFORM=ios` in `.env` | In place |
| iOS device settings in `config/capabilities.json` | In place |
| iOS page files, `pages/*_ios.py` | In place. They mirror the Android pages and assume the iOS build uses the same identifiers as accessibility IDs |
| Scenarios marked `@android @ios` (all 9) | In place |
| A run on an iOS simulator | Not done |

The iOS locators are an assumption until there is an iOS build to check them against in Appium Inspector. Where the iOS app differs, only the `_ios.py` file changes, and a scenario that does not apply on one platform is marked `@android` or `@ios` only. The hook skips a scenario that is not marked for the platform being run.

To try it: install Xcode and a simulator, run `npm run setup:ios`, and set `PLATFORM=ios`, `APP_PATH` and `DEVICE_UDID` in `.env`.

## Notes and limits

- **TC5 colour:** the test checks the message and the error icon on each field. It does not measure the red colour, which is visible in the screenshots.
- **TC5 and BUG-10:** TC5 checks that each required field shows an error, not the wording of the message. Part A marks the same case (Checkout-TC07) as failed, because two of the messages are incomplete (BUG-10).
- **Use a standard emulator image.** On a "16 KB Page Size" system image, Android shows a compatibility pop-up over the app every time it starts, and the tests do not close it.
- **No automated API test.** Login and checkout do not call a backend in this app (login works in airplane mode), so there is nothing to call. The API cases I would run are designed in [Part A, section 4](docs/part-a.md#4-api-test-cases-design).
- **CI has not been run.** `azure-pipelines.yml` needs an Azure DevOps project and the variables listed at the top of the file.
