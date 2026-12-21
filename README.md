# Mobile QA Automation: Sauce Labs My Demo App

UI test automation for the Sauce Labs My Demo App (Android 2.2.0), built with Python, Behave and Appium. This is my Senior QA Mobile take-home assignment.

| Document | Content | Location |
|---|---|---|
| Part A | Requirements, 44 test cases and 11 bug reports | [docs/part-a.pdf](docs/part-a.pdf) ([Markdown](docs/part-a.md)) |
| Part B | Automation framework and 9 automated scenarios | This repository |
| Test Report | Release status, and which bugs are blocking and which are not | [docs/test-report.pdf](docs/test-report.pdf) ([Markdown](docs/test-report.md)) |
| Automation Report | Result of the automated run, one row per scenario | [docs/sample-report/report.html](docs/sample-report/report.html) |
| Allure Report | The same run with every step | [docs/sample-report/allure-report.html](docs/sample-report/allure-report.html) |

GitHub shows the two HTML reports as code. To view one, open its link, download the file and open it in a browser.

## Contents

1. [Tech Stack](#tech-stack)
2. [Framework Design](#framework-design)
3. [Folder Structure](#folder-structure)
4. [Prerequisites](#prerequisites)
5. [Installation](#installation)
6. [Configuration](#configuration)
7. [Running the Tests](#running-the-tests)
8. [Reports](#reports)
   - [Test Report](#test-report)
   - [Automation Report](#automation-report)
   - [Allure Report](#allure-report)
9. [Test Coverage](#test-coverage)
10. [iOS and CI](#ios-and-ci)
11. [Notes and Limits](#notes-and-limits)

## Tech Stack

| Tool | Version | Purpose |
|---|---|---|
| Python | 3.13 | Language |
| Behave | 1.3.3 | BDD test runner (Gherkin scenarios) |
| Appium Server | 4.1.0 | Drives the app on the device |
| Appium UiAutomator2 Driver | 10.8.6 | Android automation driver |
| Appium Python Client | 6.7.8 | Connects the tests to the Appium server |
| Appium Inspector Plugin | 2026.12.1 | Inspects the app's screens to find locators |
| Selenium | 4.55.0 | Explicit waits (`WebDriverWait`) |
| allure-behave | 2.16.2 | Allure results (detailed report with videos) |
| python-dotenv | 1.2.4 | Reads `.env` |

All versions are pinned: Python packages in `requirements.txt`, the Appium server, the driver and the Inspector plugin in `package.json`.

Tested on macOS with Node.js 26, the Java runtime bundled with Android Studio, and an Android 17 emulator (Google Play ARM 64 image).

## Framework Design

The framework has four layers. Each layer only talks to the one below it.

| Layer | Location | Responsibility |
|---|---|---|
| Scenarios | `features/*.feature` | The tests, in Gherkin, with tags |
| Steps | `features/steps/` | Turn each sentence into a call on a page |
| Pages | `pages/` | What each screen can do, and its locators |
| Core | `core/` | Driver, waits, shared actions, locator helpers |

**Page Objects.** Each feature has three page files. `login_page.py` holds the actions, written once. `login_page_adr.py` and `login_page_ios.py` hold the locators for each platform. Steps never contain locators, so when a locator changes, only one page file changes.

**Platform Switch.** `PLATFORM` in `.env` is `android` or `ios`. `pages/app_pages.py` builds the matching page classes once per scenario, so steps never check the platform.

**Waits.** Every action in `core/base_page.py` waits for its element first, up to 15 seconds. There are no fixed sleeps and no implicit waits.

**Test Isolation.** Each scenario starts a new Appium session with the app's data cleared, so scenarios can run in any order.

**Configuration.** Device settings are in `config/capabilities.json`, the checkout address and card in `config/test_data.json`, and users in `.env`. No password is stored in the code.

**Locators.** The Android pages use resource IDs. No locator needs XPath. Three helpers in `core/android_page.py` keep the page files short:

| Helper | Finds an Element By |
|---|---|
| `by_resource_id("nameET")` | Resource ID |
| `by_text("Log In")` | Exact visible text |
| `by_resource_id_and_text("productTV", "Products")` | ID and text together, where two screens reuse one ID |

**Example: One Step, From Scenario to Screen**

`When I log in as the normal user`

1. `features/environment.py` has started the app and built the pages.
2. Behave finds the step in `features/steps/login_steps.py`.
3. The step reads the user from `.env` and calls `context.pages.login.log_in(...)`.
4. `log_in` is in `pages/login_page.py`. Its locators are in `pages/login_page_adr.py`.
5. `core/base_page.py` waits for each element, then types or taps.

## Folder Structure

```
mobile_qa_automation/
├── features/                  # Scenarios, one file per feature
│   ├── login.feature
│   ├── products.feature
│   ├── cart.feature
│   ├── checkout.feature
│   ├── steps/                 # Step definitions
│   └── environment.py         # Hooks: start the app, record it, write the report
├── pages/                     # Page objects, three files per feature
│   ├── login_page.py          # Actions, shared by both platforms
│   ├── login_page_adr.py      # Android locators
│   ├── login_page_ios.py      # iOS locators
│   └── app_pages.py           # Builds the Android or iOS pages for a scenario
├── core/                      # Shared by every page
│   ├── base_page.py           # Wait, click, type, read text
│   ├── android_page.py        # Android locator helpers and scrolling
│   ├── ios_page.py            # iOS locator helpers and scrolling
│   ├── driver.py              # Starts the Appium session
│   └── report.py              # Writes the automation report
├── config/                    # Device settings, test data, .env reader
│   ├── capabilities.json
│   ├── test_data.json
│   └── settings.py
├── scripts/
│   ├── setup.sh               # Installs the prerequisites and the project
│   └── start_appium.sh        # Starts the Appium server (and Appium Inspector)
├── docs/                      # Part A, test report, sample automation report
├── behave.ini                 # Behave settings
├── requirements.txt           # Python packages
├── package.json               # Appium server, driver and Inspector versions
├── .env.example               # Template for .env
└── azure-pipelines.yml        # CI pipeline
```

## Prerequisites

| Requirement | Installed By |
|---|---|
| macOS with [Homebrew](https://brew.sh) | You |
| [Android Studio](https://developer.android.com/studio) with an emulator | You |
| `Test_App.apk` from the assignment | You |
| Node.js, Python 3.13, Allure | `scripts/setup.sh` |
| Appium server, UiAutomator2 driver and Appium Inspector | `scripts/setup.sh` |
| Python packages | `scripts/setup.sh` |

Create the emulator with a standard system image, not a "16 KB Page Size" one (see [Notes and Limits](#notes-and-limits)).

## Installation

```bash
git clone https://github.com/Bun9494/mobile_qa_automation.git
cd mobile_qa_automation
./scripts/setup.sh
```

The script can be run again at any time. It does six things:

| Step | What It Does | Manual Command |
|---|---|---|
| 1 | Installs Node.js, Python 3.13 and Allure if missing | `brew install node python@3.13 allure` |
| 2 | Creates `.venv` and installs the Python packages | `python3.13 -m venv .venv && .venv/bin/pip install -r requirements.txt` |
| 3 | Installs the Appium server into `node_modules` | `npm install` |
| 4 | Installs the UiAutomator2 driver into `.appium` | `npm run setup:android` |
| 5 | Installs the Appium Inspector plugin into `.appium` | `npm run setup:inspector` |
| 6 | Creates `.env` from `.env.example` | `cp .env.example .env` |

It also warns if the Android SDK or Java cannot be found. Appium, its driver and the Inspector are installed inside the project folder, not globally.

## Configuration

Open `.env` and fill in the passwords. `.env` is ignored by Git.

| Variable | Required | Value |
|---|---|---|
| `NORMAL_PASSWORD` | Yes | Password of the normal user, from the assignment |
| `LOCKED_PASSWORD` | Yes | Password of the locked-out user, from the assignment |
| `APP_PATH` | No | Full path to `Test_App.apk`. Leave empty if the app is already installed |
| `DEVICE_UDID` | No | Only when more than one device is connected. `adb devices` lists them |
| `PLATFORM` | No | `android` (default) or `ios` |
| `APPIUM_URL` | No | Default `http://127.0.0.1:4723` |
| `RECORD_VIDEO` | No | `true` (default) or `false` |

## Running the Tests

1. Start the emulator.
2. Start Appium in one terminal and leave it running:

   ```bash
   ./scripts/start_appium.sh
   ```

3. Run the tests in a second terminal:

   ```bash
   .venv/bin/behave
   ```

A full run takes about 3 minutes on one emulator.

**Appium Inspector**

To look at the app's elements and check a locator, start Appium with the Inspector and open it in a browser:

```bash
./scripts/start_appium.sh --inspector
open http://127.0.0.1:4723/inspector
```

The tests run against this server too, so there is no need to restart it.

**Run by Tag**

| Command | Runs |
|---|---|
| `.venv/bin/behave --tags=@TC1` | One scenario, by its assignment ID (`@TC1` to `@TC5`, `@B1`, `@B2`) |
| `.venv/bin/behave --tags=@Login-TC06` | One scenario, by its Part A test case ID |
| `.venv/bin/behave --tags=@login` | One feature: `@login`, `@products`, `@cart`, `@checkout` |
| `.venv/bin/behave --tags=@P0` | One priority: `@P0`, `@P1`, `@P2` |
| `.venv/bin/behave --tags=@smoke` | One suite (see below) |

**Suites**

| Suite | Tag | Scenarios | When to Run |
|---|---|---|---|
| Smoke | `@smoke` | TC1 | Every build |
| End to End | `@e2e` | B1 | After smoke passes, or before a release |
| Regression | `@regression` | All 9 | Nightly, or before a release |

## Reports

There are three reports, each for a different reader.

| Report | For | Shows |
|---|---|---|
| Test Report | Product manager | Release status and open issues |
| Automation Report | Anyone | Result of the automated run |
| Allure Report | Engineers | Every step of the run, for debugging |

### Test Report

A one-page status of the testing in Part A: whether the app is ready for release, the open issues split into blockers and non-blockers, and a summary of the manual and automated results. It is written by hand from Part A.

Open it here: [docs/test-report.pdf](docs/test-report.pdf) ([Markdown](docs/test-report.md))

<img src="docs/screenshots/test-report.png" width="620">

### Automation Report

Every run writes a one-page report of the automated run to `reports/report.html`: the overall result, then one row per scenario with its priority, the Part A test case it covers, the result and the duration. A failed scenario also shows the failed step, the error and a screenshot.

<img src="docs/screenshots/report-html.png" width="760">

The report is written by `core/report.py` from the results the hooks collect during the run. It needs no extra tool.

| Output | Location |
|---|---|
| Automation report | `reports/report.html` |
| Log | `reports/test.log` |
| JUnit files for CI | `reports/junit` |
| Screen recording of each scenario | `reports/videos` |
| Screenshot of each failed step | `reports/screenshots` |
| Allure results | `reports/allure-results` |

The `reports` folder is not in Git. A sample from a full run (9 of 9 passed, 21 December 2026) is in the repo: [report.html](docs/sample-report/report.html) and [allure-report.html](docs/sample-report/allure-report.html). Download a file and open it in a browser. The sample Allure report was made with `RECORD_VIDEO=false` to keep the file small, so it has no recordings.

### Allure Report

<img src="docs/screenshots/allure-report.png" width="760">

Allure shows every step of every scenario, with the screen recording and the failure screenshot attached. Build it after a run:

```bash
allure generate reports/allure-results --clean --single-file -o reports/allure-report
open reports/allure-report/index.html
```

## Test Coverage

9 scenarios, all passing on Android.

| ID | Scenario | Feature File | Part A Case | Priority |
|---|---|---|---|---|
| TC1 | Valid user can log in | `login.feature` | Login-TC01 | P0 |
| TC2 | Username is required | `login.feature` | Login-TC06 | P1 |
| TC3 | Locked-out user cannot log in | `login.feature` | Login-TC07 | P0 |
| Extra | Password is required | `login.feature` | Login-TC08 | P1 |
| TC4 | Add a product to the cart | `cart.feature` | Checkout-TC01 | P0 |
| TC5 | Required address fields cannot be empty | `checkout.feature` | Checkout-TC07 | P1 |
| B1 (Bonus) | Complete an order | `checkout.feature` | Checkout-TC03 | P0 |
| B2 (Bonus) | Sort products by price, ascending | `products.feature` | | P2 |
| Extra | Sort products by price, descending | `products.feature` | | P2 |

## iOS and CI

**iOS.** The assignment provides the Android app only, so the tests were run on Android only. Setting `PLATFORM=ios` switches the device settings and the page files, with no change to scenarios or steps. The iOS page files (`pages/*_ios.py`) assume the iOS build uses the same identifiers as Android. They have not been run and need checking against a real iOS build. The iOS driver is installed with `npm run setup:ios`.

**CI.** `azure-pipelines.yml` installs the project, starts an emulator, runs the tests and publishes the results. It has not been run: it needs an Azure DevOps project and the variables listed at the top of the file.

## Notes and Limits

- **TC5** checks that each required field shows an error message and an error icon. It does not check the wording or the colour. Part A marks the same case (Checkout-TC07) as failed, because two of the messages are incomplete (BUG-10).
- **Emulator image.** On a "16 KB Page Size" system image, Android shows a compatibility pop-up over the app at every start, and the tests do not close it.
- **No automated API test.** Login and checkout do not call a backend in this app (login works in airplane mode). The API cases I would run are designed in [Part A, section 4](docs/part-a.md#4-api-test-cases-design).
- **Parallel runs** are not set up.
