
## Run instructions

```powershell
cd saucedemo-automation
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
playwright install
pytest
## Run instructions

```powershell
cd saucedemo-automation
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
playwright install
pytest
## Run instructions

```powershell
cd saucedemo-automation
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
playwright install
pytest
## Run instructions

```powershell
cd saucedemo-automation
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
playwright install
pytest# SauceDemo Playwright Automation

## Overview

This project is a Python 3.10+ UI automation framework for [SauceDemo](https://www.saucedemo.com). It uses pytest, Playwright's synchronous API, and the Page Object Model. Login, cart, and complete checkout behavior are covered by reusable page objects and data-driven tests.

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

Each pytest run generates a self-contained HTML report at `reports/report.html`. Failed test call phases capture a full-page screenshot and attach it to the report. The reports directory is created automatically.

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
