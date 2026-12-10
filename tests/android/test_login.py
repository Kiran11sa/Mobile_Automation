
import pytest

from src.mobile_framework.pages.android.login_page import LoginPage


@pytest.mark.android
@pytest.mark.smoke
def test_valid_login(driver):

    login_page = LoginPage(driver)

    # Navigate to login screen
    login_page.open_login_screen()

    # Verify login screen is displayed
    assert login_page.is_login_screen_displayed(), (
        "Login screen was not displayed"
    )

    # Perform login
    login_page.login(
        username="bod@example.com",
        password="10203040"
    )

    # Verify login screen is no longer displayed
    assert not login_page.is_login_screen_displayed(), (
        "Login failed: login screen is still displayed"
    )
