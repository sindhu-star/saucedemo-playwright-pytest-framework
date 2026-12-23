"""Login page object."""

from playwright.sync_api import Page

from pages.base_page import BasePage
from pages.products_page import ProductsPage


class LoginPage(BasePage):
    """Actions and locators for the SauceDemo login page."""

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.username_input = page.get_by_placeholder("Username")
        self.password_input = page.get_by_placeholder("Password")
        self.login_button = page.get_by_role("button", name="Login")
        self.error_message = page.locator('[data-test="error"]')

    def open(self, base_url: str) -> "LoginPage":
        """Open the login page."""
        self.navigate(base_url)
        return self

    def login(self, username: str, password: str) -> ProductsPage:
        """Submit credentials and return the inventory page object."""
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.click(self.login_button)
        return ProductsPage(self.page)
