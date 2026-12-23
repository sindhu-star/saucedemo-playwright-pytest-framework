import base64
from pathlib import Path
from typing import Iterator

import pytest
from playwright.sync_api import Error as PlaywrightError, Page

from pages import CartPage, CheckoutPage, LoginPage, ProductsPage
from utils.data_loader import load_test_data


def pytest_addoption(parser: pytest.Parser) -> None:
    """Add the project-specific SauceDemo URL option."""
    parser.addoption(
        "--sauce-base-url",
        action="store",
        default="https://www.saucedemo.com",
        help="Base URL for the SauceDemo application.",
    )


def pytest_configure(config: pytest.Config) -> None:
    """Create the configured report directory before test execution."""
    Path("reports").mkdir(parents=True, exist_ok=True)


@pytest.fixture(scope="session")
def base_url(pytestconfig: pytest.Config) -> str:
    """Return the application URL configured for this test run."""
    return pytestconfig.getoption("--sauce-base-url").rstrip("/")


@pytest.fixture
def login_page(page: Page) -> LoginPage:
    """Provide the login page object."""
    return LoginPage(page)


@pytest.fixture
def products_page(page: Page) -> ProductsPage:
    """Provide the inventory page object."""
    return ProductsPage(page)


@pytest.fixture
def cart_page(page: Page) -> CartPage:
    """Provide the cart page object."""
    return CartPage(page)


@pytest.fixture
def checkout_page(page: Page) -> CheckoutPage:
    """Provide the checkout page object."""
    return CheckoutPage(page)


@pytest.fixture
def logged_in_page(
    page: Page, base_url: str
) -> Iterator[ProductsPage]:
    """Open the application and return an inventory page logged in as standard user."""
    data = load_test_data()
    login = LoginPage(page).open(base_url)
    products = login.login(
        data["users"]["standard"]["username"],
        data["users"]["standard"]["password"],
    )
    yield products


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item: pytest.Item):
    """Attach a labeled screenshot for every completed test call."""
    outcome = yield
    report = outcome.get_result()
    if report.when != "call" or not (report.passed or report.failed):
        return

    page = item.funcargs.get("page")
    if page is None or page.is_closed():
        return

    try:
        screenshot = page.screenshot(full_page=True)
    except PlaywrightError as error:
        report.sections.append(("Screenshot capture failed", str(error)))
        return

    try:
        import pytest_html
    except ImportError:
        report.sections.append(
            ("Screenshot capture failed", "pytest-html is required for attachments.")
        )
        return

    status = "PASSED" if report.passed else "FAILED"
    screenshot_label = f"{item.nodeid} - {status}"
    report_extras = getattr(report, "extras", [])
    screenshot_data = base64.b64encode(screenshot).decode("ascii")
    report_extras.append(
        pytest_html.extras.image(
            screenshot_data,
            name=screenshot_label,
            mime_type="image/png",
        )
    )
    report.extras = report_extras
