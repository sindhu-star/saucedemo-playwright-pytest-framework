"""Shopping cart behavior tests."""

import pytest
from playwright.sync_api import expect

from pages.products_page import ProductsPage
from utils.data_loader import load_test_data


DATA = load_test_data()
PRODUCTS = DATA["products"]


def test_add_one_product_and_verify_cart(logged_in_page: ProductsPage) -> None:
    """Adding one product updates the badge and cart contents."""
    product = PRODUCTS[0]
    logged_in_page.add_product(product)

    expect(logged_in_page.cart_badge).to_have_text("1")
    cart = logged_in_page.open_cart()
    expect(cart.title).to_be_visible()
    assert cart.item_names() == [product]


@pytest.mark.parametrize(
    "product_names",
    [
        PRODUCTS[:2],
        PRODUCTS[:3],
    ],
    ids=["two-products", "three-products"],
)
def test_add_multiple_products_and_verify_cart(
    logged_in_page: ProductsPage, product_names: list[str]
) -> None:
    """Adding multiple products updates the badge and displays each item."""
    logged_in_page.add_products(product_names)

    expect(logged_in_page.cart_badge).to_have_text(str(len(product_names)))
    cart = logged_in_page.open_cart()
    assert set(cart.item_names()) == set(product_names)


def test_remove_product_from_cart(logged_in_page: ProductsPage) -> None:
    """Removing a product removes it from the cart contents."""
    product = PRODUCTS[0]
    logged_in_page.add_product(product)
    cart = logged_in_page.open_cart()

    cart.remove_product(product)

    assert cart.item_names() == []
    expect(cart.page.locator(".shopping_cart_badge")).to_have_count(0)
