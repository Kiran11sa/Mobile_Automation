
from appium.webdriver.common.appiumby import AppiumBy

from src.mobile_framework.core.base_page import BasePage


# from src.mobile_framework.logging.logger import get_logger


class LoginPage(BasePage):

    # def __init__(self, driver):
    #     super().__init__(driver)
    #     # self.logger = get_logger(
        #     self.__class__.__name__,
        #     platform="android"
        # )



    # Locators
    MENU_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "View menu")
    LOGIN_MENU_ITEM = (AppiumBy.ACCESSIBILITY_ID, "Login Menu Item")

    LOGIN_TITLE = (
        AppiumBy.ID,
        "com.saucelabs.mydemoapp.android:id/loginTV"
    )

    USERNAME_FIELD = (
        AppiumBy.ID,
        "com.saucelabs.mydemoapp.android:id/nameET"
    )

    PASSWORD_FIELD = (
        AppiumBy.ID,
        "com.saucelabs.mydemoapp.android:id/passwordET"
    )

    LOGIN_BUTTON = (
        AppiumBy.ID,
        "com.saucelabs.mydemoapp.android:id/loginBtn"
    )

    def open_login_screen(self):
        self.logger.info("Opening login screen")

        self.click(self.MENU_BUTTON)
        self.click(self.LOGIN_MENU_ITEM)
        self.wait_for_element(self.LOGIN_TITLE)

        self.logger.info("Login screen opened successfully")

    def enter_username(self, username):
        self.logger.info("Entering username")
        self.enter_text(self.USERNAME_FIELD, username)

    def enter_password(self, password):
        self.logger.info("Entering password")
        self.enter_text(self.PASSWORD_FIELD, password)

    def tap_login(self):
        self.logger.info("Clicking login button")
        self.click(self.LOGIN_BUTTON)

    def login(self, username, password):
        self.logger.info("Starting login process")

        self.enter_username(username)
        self.enter_password(password)
        self.tap_login()

        self.logger.info("Login actions completed")

    def is_login_screen_displayed(self):
        """Check whether the login screen is displayed."""
        return self.is_visible(self.LOGIN_TITLE)
