import allure
import pytest

from api.booking_client import BookingClient
from config.settings import Settings, get_settings
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.logger import attach_file_handler

# ---------------------------------------------------------------- logging --
@pytest.fixture(scope="session", autouse=True)
def _file_logging():
    attach_file_handler()


# ----------------------------------------------------------------- config --
@pytest.fixture(scope="session")
def settings() -> Settings:
    return get_settings()


# -------------------------------------------------------------------- api --
@pytest.fixture(scope="session")
def booking_client(settings: Settings) -> BookingClient:
    """One authenticated client per run — auth once, reuse the token."""
    client = BookingClient(
        settings.api_base_url,
        settings.api_username,
        settings.api_password,
        timeout=settings.api_timeout_s,
    )
    client.authenticate()
    return client


# --------------------------------------------------------------------- ui --
@pytest.fixture
def login_page(page, settings: Settings) -> LoginPage:
    """A fresh browser page already on the login screen.
    (`page` comes from pytest-playwright.)"""
    return LoginPage(page).load(settings.base_url)


@pytest.fixture
def inventory_page(login_page: LoginPage, settings: Settings) -> InventoryPage:
    """Start the test already logged in as the standard user."""
    return login_page.login(settings.standard_user, settings.ui_password)


# -------------------------------------------------------------- reporting --
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Attach a full-page screenshot to the Allure report when a UI test fails."""
    outcome = yield
    report = outcome.get_result()
    if report.when != "call" or not report.failed:
        return
    page = getattr(item, "funcargs", {}).get("page")
    if page is None:
        return
    try:
        allure.attach(
            page.screenshot(full_page=True),
            name=f"{item.name}-failure",
            attachment_type=allure.attachment_type.PNG,
        )
    except Exception:
        # Never let reporting mask the real test failure.
        pass
