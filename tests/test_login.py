"""Login behavior tests."""

import pytest
from playwright.sync_api import expect

from pages.login_page import LoginPage
from utils.data_loader import load_test_data


DATA = load_test_data()


def test_standard_user_can_log_in(login_page: LoginPage, base_url: str) -> None:
    """A standard user reaches the inventory page after logging in."""
    user = DATA["users"]["standard"]
    products_page = login_page.open(base_url).login(
        user["username"], user["password"]
    )

    expect(products_page.title).to_be_visible()
    expect(products_page.page).to_have_url(f"{base_url}/inventory.html")


@pytest.mark.parametrize("credentials", DATA["invalid_login_attempts"])
def test_invalid_credentials_show_error(
    login_page: LoginPage, base_url: str, credentials: dict[str, str]
) -> None:
    """Invalid credential combinations display the expected login error."""
    login_page.open(base_url).login(
        credentials["username"], credentials["password"]
    )

    expect(login_page.error_message).to_be_visible()
    expect(login_page.error_message).to_have_text(credentials["expected_error"])


def test_locked_out_user_sees_locked_out_error(
    login_page: LoginPage, base_url: str
) -> None:
    """A locked-out user is prevented from entering the inventory."""
    user = DATA["users"]["locked_out"]
    login_page.open(base_url).login(user["username"], user["password"])

    expect(login_page.error_message).to_have_text(
        DATA["login_errors"]["locked_out"]
    )
