"""Login input edge-case tests."""

import pytest
from playwright.sync_api import expect

from pages.login_page import LoginPage
from utils.data_loader import load_test_data


DATA = load_test_data()
EDGE_CASES = DATA["login_edge_cases"]
INVALID_ERROR = DATA["login_errors"]["invalid_credentials"]


@pytest.mark.parametrize(
    "credentials",
    EDGE_CASES["space_inputs"],
    ids=[
        "username-leading-space",
        "username-trailing-space",
        "password-leading-space",
        "password-trailing-space",
    ],
)
def test_login_does_not_trim_leading_or_trailing_spaces(
    login_page: LoginPage, base_url: str, credentials: dict[str, str]
) -> None:
    """Leading or trailing spaces make otherwise valid credentials invalid."""
    login_page.open(base_url).login(
        credentials["username"], credentials["password"]
    )

    expect(login_page.error_message).to_have_text(INVALID_ERROR)
    expect(login_page.page).to_have_url(f"{base_url}/")


@pytest.mark.parametrize(
    "credentials",
    EDGE_CASES["unicode_inputs"],
    ids=["unicode-username", "non-ascii-password"],
)
def test_login_rejects_unicode_and_non_ascii_credentials(
    login_page: LoginPage, base_url: str, credentials: dict[str, str]
) -> None:
    """Unicode and non-ASCII inputs are handled as invalid credentials."""
    login_page.open(base_url).login(
        credentials["username"], credentials["password"]
    )

    expect(login_page.error_message).to_have_text(INVALID_ERROR)
    expect(login_page.page).to_have_url(f"{base_url}/")


@pytest.mark.parametrize(
    "credentials",
    EDGE_CASES["case_sensitive_inputs"],
    ids=["uppercase-username", "uppercase-password"],
)
def test_login_credentials_are_case_sensitive(
    login_page: LoginPage, base_url: str, credentials: dict[str, str]
) -> None:
    """Changing the case of either credential prevents authentication."""
    login_page.open(base_url).login(
        credentials["username"], credentials["password"]
    )

    expect(login_page.error_message).to_have_text(INVALID_ERROR)
    expect(login_page.page).to_have_url(f"{base_url}/")
