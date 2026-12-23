"""Cart page object."""

from playwright.sync_api import Page

from pages.base_page import BasePage
from pages.checkout_page import CheckoutPage


class CartPage(BasePage):
    """Actions and locators for the shopping cart."""

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.title = page.get_by_text("Your Cart", exact=True)
        self.cart_items = page.locator(".inventory_item_name:visible")
        self.continue_shopping_button = page.get_by_role(
            "button", name="Continue Shopping"
        )
        self.checkout_button = page.get_by_role("button", name="Checkout")

    def item_names(self) -> list[str]:
        """Return names of all products currently in the cart."""
        return self.page.locator(".inventory_item_name:visible").all_inner_texts()

    def remove_product(self, product_name: str) -> "CartPage":
        """Remove a product from the cart by its displayed name."""
        item = self.cart_items.filter(has_text=product_name).locator("xpath=../..")
        self.click(item.get_by_role("button", name="Remove"), force=True)
        return self

    def checkout(self) -> CheckoutPage:
        """Start checkout and return its page object."""
        self.click(self.checkout_button)
        return CheckoutPage(self.page)
