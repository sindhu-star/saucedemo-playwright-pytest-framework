"""Login credential length boundary tests."""

import pytest
from playwright.sync_api import expect

from pages.login_page import LoginPage
from utils.data_loader import load_test_data


DATA = load_test_data()
LENGTHS = DATA["login_boundary_lengths"]
STANDARD_USER = DATA["users"]["standard"]
INVALID_ERROR = DATA["login_errors"]["invalid_credentials"]

BOUNDARY_CASES = [
    pytest.param(
        field,
        length,
        id=f"{field}-{boundary_name}",
    )
    for field in ("username", "password")
    for boundary_name, length in (
        ("one-char-below-minimum", LENGTHS["minimum_probe"] - 1),
        ("minimum", LENGTHS["minimum_probe"]),
        ("maximum", LENGTHS["maximum_probe"]),
        ("one-char-above-maximum", LENGTHS["maximum_probe"] + 1),
    )
]


@pytest.mark.parametrize(
    ("field", "length"),
    BOUNDARY_CASES,
)
def test_login_rejects_credentials_at_length_boundaries(
    login_page: LoginPage,
    base_url: str,
    field: str,
    length: int,
) -> None:
    """Probe both credential fields at, below, and above chosen length bounds."""
    credentials = {
        "username": STANDARD_USER["username"],
        "password": STANDARD_USER["password"],
    }
    credentials[field] = "x" * length
    login_page.open(base_url).login(
        credentials["username"],
        credentials["password"],
    )

    expect(login_page.error_message).to_have_text(INVALID_ERROR)
    expect(login_page.page).to_have_url(f"{base_url}/")


@pytest.mark.parametrize("field", ["username", "password"])
def test_login_handles_very_long_credentials_without_truncation_or_crash(
    login_page: LoginPage, base_url: str, field: str
) -> None:
    """Very long values remain in the input and are rejected without a redirect."""
    long_value = "x" * LENGTHS["very_long_probe"]
    credentials = {
        "username": STANDARD_USER["username"],
        "password": STANDARD_USER["password"],
    }
    credentials[field] = long_value

    login_page.open(base_url)
    login_page.username_input.fill(credentials["username"])
    login_page.password_input.fill(credentials["password"])
    target_input = (
        login_page.username_input if field == "username" else login_page.password_input
    )
    assert target_input.input_value() == long_value
    login_page.login_button.click()

    expect(login_page.error_message).to_have_text(INVALID_ERROR)
    expect(login_page.page).to_have_url(f"{base_url}/")
