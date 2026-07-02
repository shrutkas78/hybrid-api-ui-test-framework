from playwright.sync_api import Page

from pages.base_page import BasePage


class CheckoutPage(BasePage):
    """Covers all three checkout steps: your info -> overview -> complete."""

    def __init__(self, page: Page):
        super().__init__(page)
        self.first_name = page.locator("[data-test='firstName']")
        self.last_name = page.locator("[data-test='lastName']")
        self.postal_code = page.locator("[data-test='postalCode']")
        self.continue_button = page.locator("[data-test='continue']")
        self.finish_button = page.locator("[data-test='finish']")
        self.complete_header = page.locator("[data-test='complete-header']")

    def fill_customer_info(
        self, first_name: str, last_name: str, postal_code: str
    ) -> "CheckoutPage":
        self.log.info("Checking out as %s %s", first_name, last_name)
        self.first_name.fill(first_name)
        self.last_name.fill(last_name)
        self.postal_code.fill(postal_code)
        self.continue_button.click()
        return self

    def finish(self) -> "CheckoutPage":
        self.finish_button.click()
        return self
