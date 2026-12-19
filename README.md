# QA Mobile Take-home Assignment

Tests for Sauce Labs My Demo App for Android 2.2.0, written in Python with Behave and Appium.

- **Part A:** [requirements, test cases and bugs](docs/part-a.md)
- **Part B:** this project

## What is automated

| Scenario | File | Android | iOS |
|---|---|---|---|
| TC1 Valid login | `features/login.feature` | Yes | Written, not run |
| TC2 Empty username | `features/login.feature` | Yes | Written, not run |
| TC3 Locked-out user | `features/login.feature` | Yes | Skipped |
| Login-TC08 Empty password (extra) | `features/login.feature` | Yes | Skipped |
| TC4 Add to cart | `features/cart.feature` | Yes | Written, not run |
| TC5 Missing address | `features/checkout.feature` | Yes | Skipped |
| B1 Full checkout (bonus) | `features/checkout.feature` | Yes | Written, not run |
| B2 Sort by price (bonus) | `features/products.feature` | Yes | Written, not run |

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

1. Start the emulator.
2. In one terminal, start Appium:

   ```bash
   export ANDROID_HOME="$HOME/Library/Android/sdk"
   export JAVA_HOME="/Applications/Android Studio.app/Contents/jbr/Contents/Home"
   npm run appium
   ```

3. In a second terminal, run the tests:

   ```bash
   .venv/bin/behave                    # everything
   .venv/bin/behave --tags=@required   # TC1 to TC5
   .venv/bin/behave --tags=@TC1        # one scenario
   .venv/bin/behave --tags=@login      # one feature: @login, @cart, @checkout, @products
   .venv/bin/behave --tags=@Login-AC02    # tests for one requirement in Part A
   .venv/bin/behave --tags=@P0          # by priority: @P0, @P1, @P2
   .venv/bin/behave --tags=@negative   # one type: @positive, @negative
   .venv/bin/behave --tags=@ios        # scenarios that support a platform: @android, @ios
   .venv/bin/behave --tags=@smoke      # one suite: @smoke (3 main happy paths), @regression (everything), @e2e (full order)
   ```

Each scenario starts with the app's data cleared, so they can run in any order.

## Test report

After a run, open `reports/report.html`. A log of each run is in `reports/test.log`. JUnit files for CI are in `reports/junit`, a screen recording of each scenario is in `reports/videos`, and a screenshot of each failed step is in `reports/screenshots`. Set `RECORD_VIDEO=false` in `.env` to run without recordings.

For the Allure report, install the Allure command-line tool once (`brew install allure`), then after a run:

```bash
allure generate reports/allure-results --clean --single-file -o reports/allure-report
open reports/allure-report/index.html
```

In Allure, each scenario has its screen recording attached, a failed step has its screenshot attached, and the tags can be used as filters. Delete `reports/allure-results` before a run to keep older runs out of the report.

The `reports` folder is not in Git. A sample of both reports from a full run (8 of 8 passed, 19 December 2026) is in `docs/sample-report`.

## Project layout

```
features/              Scenarios in plain English
  steps/               Connects each sentence to the pages
  environment.py       Starts, records and stops the app for each scenario
pages/                 One set of files per feature, for example:
  login_page.py        What the screen can do, on both platforms
  login_page_adr.py    Android locators
  login_page_ios.py    iOS locators
  page_factory.py      Picks the Android or iOS pages
core/                  Used by every page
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
4. `page_factory.py` has already chosen `LoginPageAdr`, because `PLATFORM=android`.
5. `log_in` is in `login_page.py`. The locators it uses are in `login_page_adr.py`.
6. `base_page.py` waits for each element, then types or taps.

When a locator changes, only the `_adr` or `_ios` file changes. The steps never contain locators.

## Helpers

These are small functions of our own in `core/`. They are not part of Appium. Each one is used by at least one page.

**Locator helpers** build the locator pair Appium expects, so the page files stay short. For example, `by_id("nameET")` returns `(AppiumBy.ID, "com.saucelabs.mydemoapp.android:id/nameET")`. The package name comes from `config/capabilities.json`, so it is written in one place.

| Platform | Helper | Finds an element by |
|---|---|---|
| Android | `by_id("nameET")` | Resource ID |
| Android | `by_text("Log In")` | Exact visible text (UiAutomator) |
| Android | `title("productTV", "Products")` | Resource ID and text together, where screens reuse one ID |
| iOS | `by_id("More-tab-item")` | Accessibility ID |
| iOS | `button("Login")`, `text("Login")` | A button or text element with that label (predicate) |
| iOS | `field("Full Name")` | An input field with that placeholder (predicate) |
| iOS | `text_in(screen, position)` | The nth text element inside a named screen (class chain) |

**Page actions** are shared by every page through `base_page.py`. Each one waits for the element first, so the tests have no fixed sleeps.

| Method | What it does |
|---|---|
| `wait_until_visible(locator)` | Waits until the element is on screen, up to 15 seconds |
| `tap(locator)` | Waits until the element can be tapped, then taps it |
| `type_into(locator, value)` | Scrolls to the field, clears it, types, and hides the keyboard |
| `text_of(locator)` | Returns the element's text |
| `is_visible(locator)` | Returns true or false without failing the test |
| `is_open()` | True when the page's `TITLE` element is shown |
| `scroll_to(locator)`, `scroll_to_top()` | Scrolling, written separately for Android and iOS |

**Choosing a locator.** The order is: a good accessibility ID, then a unique resource ID, then the platform's own search (UiAutomator on Android, predicate or class chain on iOS), and XPath last. On Android the accessibility labels are long sentences and some repeat, for example "Product Image" on every picture, so the Android pages use resource IDs. The iOS app has short identifiers, so the iOS pages use those. No locator needed XPath.

## Notes and limits

- **TC5 colour:** the test checks the message and the error icon on each field. It does not measure the red colour, which is visible in the screenshots.
- **Compatibility pop-up:** new Android versions show a system pop-up about 16 KB pages. The tests close it.
- **iOS has not been run.** It needs Xcode, a simulator and the iOS app. The locators come from the app's [public source code](https://github.com/saucelabs/my-demo-app-ios) and may need changes. To try it, run `npm run setup:ios` and set `PLATFORM=ios`, `APP_PATH` and `DEVICE_UDID` in `.env`.
- **TC3, TC5 and Login-TC08 are skipped on iOS.** They are tagged `@android` only; scenarios that support both carry `@android @ios`. The iOS source has no locked-out message, and it shows one alert at a time instead of an error on each field. The empty password message was only checked on Android.
- **CI has not been run.** `azure-pipelines.yml` needs an Azure DevOps project and the variables listed at the top of the file.
