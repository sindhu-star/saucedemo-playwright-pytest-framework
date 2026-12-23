# SauceDemo Playwright Automation
![Test Report](doc/report.png)

## Development Approach
*This project was built with AI assistance using GitHub Copilot, and reviewed and tested by me.*

## Overview

This project is a Python 3.10+ UI automation framework for [SauceDemo](https://www.saucedemo.com). It uses pytest, Playwright's synchronous API, and the Page Object Model. Login, cart, and complete checkout behavior are covered by reusable page objects and data-driven tests. Login coverage includes invalid and empty credentials, injection-like input, input lengths, whitespace, Unicode, case sensitivity, repeated failures, and click/Enter submission.

## Test coverage

See the [complete test case inventory](doc/test_cases.md) for the test cases, inputs, expected results, and classifications.

## Prerequisites

- Python 3.10 or newer
- pip
- A supported Playwright browser (installed in the setup steps)

## Setup

From the project directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
playwright install
```

On macOS or Linux, activate the environment with `source .venv/bin/activate`.

## Running tests

Run the complete test suite:

```powershell
pytest
```

Run a specific test file:

```powershell
pytest tests/test_login.py
```

Run tests with a visible browser or choose a browser:

```powershell
pytest --headed
pytest --browser firefox
pytest --browser webkit --headed
```

By default, pytest-playwright launches Chromium in headless mode. The `--headed` switch opens the selected browser with a visible window. Supported browser names are `chromium`, `firefox`, and `webkit`.

Configure the application URL with the project option:

```powershell
pytest --sauce-base-url https://www.saucedemo.com
```

## HTML report

Each pytest run generates a self-contained HTML report at `reports/report.html`. Every passed or failed test call captures a full-page screenshot. The report displays the screenshot inline for its test entry and labels it with the test name and `PASSED` or `FAILED` status. The reports directory is created automatically.

The login page does not define minimum or maximum credential lengths. Boundary probes use lengths 2 and 255 characters as explicit test values; these tests check that inputs are handled safely and do not imply that the application enforces those limits.

## CI pipeline

GitHub Actions runs on every push and pull request. The workflow checks out the project, installs Python dependencies and Playwright browsers, runs pytest headlessly on the default Chromium browser, then uploads the `reports/` directory as an artifact even when the tests fail.

## Project structure

```text
saucedemo-automation/
├── pages/                 # Page objects and shared page helpers
├── tests/                 # pytest tests and shared fixtures
├── test_data/             # JSON users, products, and checkout data
├── utils/                 # Test-data loading utilities
├── .github/workflows/     # GitHub Actions workflow
├── pytest.ini             # pytest configuration and HTML report options
├── requirements.txt       # Python dependencies
└── README.md               # Setup and usage documentation
```
