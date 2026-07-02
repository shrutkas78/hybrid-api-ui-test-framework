from playwright.sync_api import Page

from pages.base_page import BasePage
from pages.inventory_page import InventoryPage


class LoginPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.username_input = page.locator("[data-test='username']")
        self.password_input = page.locator("[data-test='password']")
        self.login_button = page.locator("[data-test='login-button']")
        self.error_message = page.locator("[data-test='error']")

    def load(self, base_url: str) -> "LoginPage":
        self.log.info("Opening %s", base_url)
        self.page.goto(base_url)
        return self

    def login(self, username: str, password: str) -> InventoryPage:
        """Successful logins land on the inventory page, so return it —
        callers get a compile-time-checked user journey."""
        self.log.info("Logging in as %r", username)
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()
        return InventoryPage(self.page)
