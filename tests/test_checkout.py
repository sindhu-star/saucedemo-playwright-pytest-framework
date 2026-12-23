"""End-to-end checkout tests."""

from playwright.sync_api import expect

from pages.products_page import ProductsPage
from utils.data_loader import load_test_data


DATA = load_test_data()


def test_user_completes_checkout(logged_in_page: ProductsPage) -> None:
    """A user can purchase products and see the order confirmation."""
    product_names = DATA["products"][:2]
    shipping = DATA["checkout"]
    logged_in_page.add_products(product_names)

    cart = logged_in_page.open_cart()
    assert set(cart.item_names()) == set(product_names)
    checkout = cart.checkout()
    expect(checkout.title).to_have_text("Checkout: Your Information")

    checkout.fill_shipping_information(
        shipping["first_name"],
        shipping["last_name"],
        shipping["postal_code"],
    ).continue_to_overview()
    expect(checkout.title).to_have_text("Checkout: Overview")
    assert set(
        checkout.page.locator(".inventory_item_name:visible").all_inner_texts()
    ) == set(product_names)

    checkout.finish_order()
    expect(checkout.confirmation_message).to_be_visible()
    assert checkout.confirmation_text() == "Thank you for your order!"
