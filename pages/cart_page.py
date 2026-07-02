from playwright.sync_api import Page

from pages.base_page import BasePage
from pages.checkout_page import CheckoutPage


class CartPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.item_names = page.locator("[data-test='inventory-item-name']")
        self.checkout_button = page.locator("[data-test='checkout']")

    def checkout(self) -> CheckoutPage:
        self.checkout_button.click()
        return CheckoutPage(self.page)
