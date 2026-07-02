import pytest
from playwright.sync_api import expect

from utils.data_factory import checkout_customer

pytestmark = pytest.mark.ui

ITEMS = ["Sauce Labs Backpack", "Sauce Labs Bike Light"]


class TestCheckout:
    @pytest.mark.smoke
    def test_end_to_end_purchase(self, inventory_page):
        # Add items and verify the badge counts them.
        for item in ITEMS:
            inventory_page.add_to_cart(item)
        expect(inventory_page.cart_badge).to_have_text(str(len(ITEMS)))

        # Cart shows exactly what we added, in order.
        cart = inventory_page.open_cart()
        expect(cart.item_names).to_have_text(ITEMS)

        # Complete checkout with generated customer data.
        checkout = cart.checkout()
        customer = checkout_customer()
        checkout.fill_customer_info(
            customer["first_name"], customer["last_name"], customer["postal_code"]
        ).finish()

        expect(checkout.complete_header).to_have_text("Thank you for your order!")
