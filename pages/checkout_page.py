"""Checkout page object covering information, overview, and completion."""

from playwright.sync_api import Page

from pages.base_page import BasePage


class CheckoutPage(BasePage):
    """Actions and locators for every checkout step."""

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.first_name_input = page.get_by_placeholder("First Name")
        self.last_name_input = page.get_by_placeholder("Last Name")
        self.postal_code_input = page.get_by_placeholder("Zip/Postal Code")
        self.continue_button = page.get_by_role("button", name="Continue")
        self.finish_button = page.get_by_role("button", name="Finish")
        self.cancel_button = page.get_by_role("button", name="Cancel")
        self.title = page.locator(".title")
        self.confirmation_message = page.get_by_text(
            "Thank you for your order!", exact=True
        )

    def fill_shipping_information(
        self, first_name: str, last_name: str, postal_code: str
    ) -> "CheckoutPage":
        """Fill checkout step one."""
        self.first_name_input.fill(first_name)
        self.last_name_input.fill(last_name)
        self.postal_code_input.fill(postal_code)
        return self

    def continue_to_overview(self) -> "CheckoutPage":
        """Submit shipping information and advance to checkout step two."""
        self.click(self.continue_button)
        return self

    def finish_order(self) -> "CheckoutPage":
        """Place the order and advance to the completion page."""
        self.click(self.finish_button)
        return self

    def confirmation_text(self) -> str:
        """Return the checkout completion confirmation."""
        return self.get_text(self.confirmation_message)
