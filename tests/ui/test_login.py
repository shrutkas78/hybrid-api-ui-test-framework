import pytest
from playwright.sync_api import expect

pytestmark = pytest.mark.ui


class TestLogin:
    @pytest.mark.smoke
    def test_standard_user_can_log_in(self, login_page, settings):
        inventory = login_page.login(settings.standard_user, settings.ui_password)
        expect(inventory.title).to_have_text("Products")

    @pytest.mark.regression
    @pytest.mark.parametrize(
        ("username", "password", "expected_error"),
        [
            ("standard_user", "wrong_password", "Username and password do not match"),
            ("locked_out_user", "secret_sauce", "Sorry, this user has been locked out"),
            ("", "", "Username is required"),
        ],
        ids=["wrong-password", "locked-out-user", "empty-credentials"],
    )
    def test_invalid_login_shows_error(self, login_page, username, password, expected_error):
        login_page.login(username, password)
        expect(login_page.error_message).to_contain_text(expected_error)
