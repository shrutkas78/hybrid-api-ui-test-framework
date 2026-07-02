from playwright.sync_api import Page

from pages.base_page import BasePage
from pages.cart_page import CartPage


class InventoryPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.title = page.locator("[data-test='title']")
        self.cart_badge = page.locator("[data-test='shopping-cart-badge']")
        self.cart_link = page.locator("[data-test='shopping-cart-link']")

    @staticmethod
    def _slug(item_name: str) -> str:
        """'Sauce Labs Backpack' -> 'sauce-labs-backpack' (used in data-test ids)."""
        return item_name.lower().replace(" ", "-")

    def add_to_cart(self, item_name: str) -> "InventoryPage":
        self.log.info("Adding to cart: %s", item_name)
        self.page.locator(f"[data-test='add-to-cart-{self._slug(item_name)}']").click()
        return self

    def open_cart(self) -> CartPage:
        self.cart_link.click()
        return CartPage(self.page)
