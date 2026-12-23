"""Inventory page object."""

from playwright.sync_api import Locator, Page

from pages.base_page import BasePage
from pages.cart_page import CartPage


class ProductsPage(BasePage):
    """Actions and locators for the inventory page."""

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.title = page.get_by_text("Products", exact=True)
        self.cart_badge = page.locator(".shopping_cart_badge")
        self.cart_link = page.locator(".shopping_cart_link")

    def add_product(self, product_name: str) -> "ProductsPage":
        """Add a product to the cart by its displayed name."""
        product = self.page.locator(".inventory_item").filter(
            has=self.page.get_by_text(product_name, exact=True)
        )
        self.click(product.get_by_role("button", name="Add to cart"))
        return self

    def add_products(self, product_names: list[str]) -> "ProductsPage":
        """Add several products to the cart."""
        for product_name in product_names:
            self.add_product(product_name)
        return self

    def product_add_button(self, product_name: str) -> Locator:
        """Return the add-to-cart button for a product."""
        product = self.page.locator(".inventory_item").filter(
            has=self.page.get_by_text(product_name, exact=True)
        )
        return product.get_by_role("button", name="Add to cart")

    def get_cart_count(self) -> int:
        """Return the current cart badge count, or zero when it is absent."""
        if not self.cart_badge.is_visible():
            return 0
        return int(self.get_text(self.cart_badge))

    def open_cart(self) -> CartPage:
        """Open the cart and return its page object."""
        self.click(self.cart_link)
        cart_page = CartPage(self.page)
        self.wait(cart_page.title)
        return cart_page
