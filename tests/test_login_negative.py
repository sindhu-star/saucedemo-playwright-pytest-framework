"""Negative login scenarios."""

import pytest
from playwright.sync_api import expect

from pages.login_page import LoginPage
from utils.data_loader import load_test_data


DATA = load_test_data()
NEGATIVE_CASES = DATA["negative_login_cases"]
LOGIN_ERRORS = DATA["login_errors"]


def assert_login_rejected(
    login_page: LoginPage,
    base_url: str,
    username: str,
    password: str,
    expected_error: str,
) -> None:
    """Submit credentials and verify the login page displays the expected error."""
    login_page.open(base_url).login(username, password)

    expect(login_page.error_message).to_have_text(expected_error)
    expect(login_page.page).to_have_url(f"{base_url}/")


@pytest.mark.parametrize(
    "case_name",
    [
        "invalid_username_valid_password",
        "valid_username_invalid_password",
        "both_invalid",
    ],
)
def test_login_rejects_invalid_credential_combinations(
    login_page: LoginPage, base_url: str, case_name: str
) -> None:
    """Reject invalid usernames, passwords, and username/password pairs."""
    case = NEGATIVE_CASES[case_name]
    assert_login_rejected(
        login_page,
        base_url,
        case["username"],
        case["password"],
        case["expected_error"],
    )


@pytest.mark.parametrize(
    "credentials",
    NEGATIVE_CASES["empty_fields"],
    ids=["empty-username", "empty-password", "both-empty"],
)
def test_login_shows_required_field_error_for_empty_inputs(
    login_page: LoginPage, base_url: str, credentials: dict[str, str]
) -> None:
    """Empty username or password fields are rejected with field-specific errors."""
    assert_login_rejected(
        login_page,
        base_url,
        credentials["username"],
        credentials["password"],
        credentials["expected_error"],
    )


@pytest.mark.parametrize(
    "credentials",
    NEGATIVE_CASES["whitespace_fields"],
    ids=["whitespace-username", "whitespace-password", "both-whitespace"],
)
def test_login_rejects_whitespace_only_credentials(
    login_page: LoginPage, base_url: str, credentials: dict[str, str]
) -> None:
    """Whitespace-only credentials do not authenticate or redirect."""
    assert_login_rejected(
        login_page,
        base_url,
        credentials["username"],
        credentials["password"],
        credentials["expected_error"],
    )


@pytest.mark.parametrize(
    "credentials",
    NEGATIVE_CASES["injection_inputs"],
    ids=["sql-auth-bypass", "script-tag", "sql-and-script-special-characters"],
)
def test_login_rejects_injection_and_special_character_inputs(
    login_page: LoginPage, base_url: str, credentials: dict[str, str]
) -> None:
    """SQL-like and markup inputs are treated as invalid credentials."""
    assert_login_rejected(
        login_page,
        base_url,
        credentials["username"],
        credentials["password"],
        LOGIN_ERRORS["invalid_credentials"],
    )


@pytest.mark.parametrize("submit_method", ["click", "enter"])
def test_invalid_login_is_rejected_when_submitted_by_click_or_enter(
    login_page: LoginPage, base_url: str, submit_method: str
) -> None:
    """Clicking Login and pressing Enter both submit and reject invalid credentials."""
    invalid = DATA["users"]["invalid"]
    login_page.open(base_url)
    login_page.username_input.fill(invalid["username"])
    login_page.password_input.fill(invalid["password"])

    if submit_method == "enter":
        login_page.password_input.press("Enter")
    else:
        login_page.login_button.click()

    expect(login_page.error_message).to_have_text(
        LOGIN_ERRORS["invalid_credentials"]
    )
    expect(login_page.page).to_have_url(f"{base_url}/")


def test_repeated_failed_attempts_do_not_lock_standard_user(
    login_page: LoginPage, base_url: str
) -> None:
    """Repeated failures stay on login; the demo standard account remains usable."""
    invalid = DATA["users"]["invalid"]
    standard = DATA["users"]["standard"]
    login_page.open(base_url)

    for _ in range(3):
        login_page.login(invalid["username"], invalid["password"])
        expect(login_page.error_message).to_have_text(
            LOGIN_ERRORS["invalid_credentials"]
        )
        expect(login_page.page).to_have_url(f"{base_url}/")

    products_page = login_page.login(standard["username"], standard["password"])
    expect(products_page.title).to_be_visible()
    expect(products_page.page).to_have_url(f"{base_url}/inventory.html")
