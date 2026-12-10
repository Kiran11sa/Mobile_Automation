
from pathlib import Path
from typing import Optional, Tuple, List

from appium.webdriver.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from selenium.common.exceptions import (
    TimeoutException,
    NoSuchElementException,
    StaleElementReferenceException
)

from src.mobile_framework.logging.logger import get_logger


Locator = Tuple[str, str]


class BasePage:
    """
    Base class containing reusable Appium element interactions.

    All platform-specific page classes should inherit from this class.
    """

    def __init__(
        self,
        driver: WebDriver,
        timeout: int = 15
    ):
        self.driver = driver
        self.timeout = timeout

        # Initialize explicit wait
        self.wait = WebDriverWait(
            self.driver,
            self.timeout,
            poll_frequency=0.5
        )

        # Initialize platform-specific logger
        platform = driver.capabilities.get(
            "platformName", "Android"
        ).lower()

        self.logger = get_logger(
            self.__class__.__name__,
            platform=platform
        )

    # --------------------------------------------------
    # ELEMENT FINDING
    # --------------------------------------------------

    def find_element(self, locator: Locator) -> WebElement:
        """Find an element after waiting until it is present."""
        return self.wait.until(
            EC.presence_of_element_located(locator)
        )

    def find_elements(self, locator: Locator) -> List[WebElement]:
        """Return all matching elements."""
        return self.driver.find_elements(*locator)

    # --------------------------------------------------
    # ELEMENT INTERACTIONS
    # --------------------------------------------------

    def click(self, locator: Locator) -> None:
        """Wait until an element is clickable and click it."""
        element = self.wait.until(
            EC.element_to_be_clickable(locator)
        )
        element.click()

    def enter_text(
        self,
        locator: Locator,
        text: str,
        clear_first: bool = True
    ) -> None:
        """Enter text into an input field."""
        element = self.wait.until(
            EC.visibility_of_element_located(locator)
        )

        if clear_first:
            element.clear()

        element.send_keys(text)

    def clear_text(self, locator: Locator) -> None:
        """Clear the text from an input field."""
        element = self.wait.until(
            EC.visibility_of_element_located(locator)
        )
        element.clear()

    # --------------------------------------------------
    # ELEMENT INFORMATION
    # --------------------------------------------------

    def get_text(self, locator: Locator) -> str:
        """Get visible text from an element."""
        element = self.find_element(locator)
        return element.text

    def get_attribute(
        self,
        locator: Locator,
        attribute: str
    ) -> Optional[str]:
        """Get an element attribute."""
        element = self.find_element(locator)
        return element.get_attribute(attribute)

    # --------------------------------------------------
    # ELEMENT VALIDATIONS
    # --------------------------------------------------

    def is_visible(
        self,
        locator: Locator,
        timeout: int = 5
    ) -> bool:
        """Check whether an element becomes visible."""
        try:
            WebDriverWait(
                self.driver,
                timeout
            ).until(
                EC.visibility_of_element_located(locator)
            )
            return True

        except (
            TimeoutException,
            NoSuchElementException,
            StaleElementReferenceException
        ):
            return False

    def is_present(self, locator: Locator) -> bool:
        """Check whether an element exists in the UI hierarchy."""
        return len(self.find_elements(locator)) > 0

    def is_enabled(self, locator: Locator) -> bool:
        """Check whether an element is enabled."""
        try:
            return self.find_element(locator).is_enabled()

        except (
            TimeoutException,
            NoSuchElementException,
            StaleElementReferenceException
        ):
            return False

    # --------------------------------------------------
    # EXPLICIT WAITS
    # --------------------------------------------------

    def wait_for_element(
        self,
        locator: Locator,
        timeout: Optional[int] = None
    ) -> WebElement:
        """Wait until an element is visible."""
        wait = WebDriverWait(
            self.driver,
            timeout or self.timeout
        )

        return wait.until(
            EC.visibility_of_element_located(locator)
        )

    def wait_for_clickable(
        self,
        locator: Locator,
        timeout: Optional[int] = None
    ) -> WebElement:
        """Wait until an element is clickable."""
        wait = WebDriverWait(
            self.driver,
            timeout or self.timeout
        )

        return wait.until(
            EC.element_to_be_clickable(locator)
        )

    def wait_for_invisible(
        self,
        locator: Locator,
        timeout: Optional[int] = None
    ) -> bool:
        """Wait until an element becomes invisible or disappears."""
        wait = WebDriverWait(
            self.driver,
            timeout or self.timeout
        )

        return wait.until(
            EC.invisibility_of_element_located(locator)
        )

    # --------------------------------------------------
    # KEYBOARD
    # --------------------------------------------------

    def hide_keyboard(self) -> None:
        """Hide the mobile device keyboard if it is displayed."""
        try:
            if self.driver.is_keyboard_shown():
                self.driver.hide_keyboard()

        except Exception as error:
            self.logger.warning(
                "Unable to hide keyboard: %s", error
            )

    # --------------------------------------------------
    # PAGE INFORMATION
    # --------------------------------------------------

    def get_page_source(self) -> str:
        """Return the current UI hierarchy."""
        return self.driver.page_source

    def take_screenshot(self, file_path: str) -> bool:
        """Capture a screenshot and save it to the given path."""
        path = Path(file_path)

        path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        return self.driver.save_screenshot(str(path))
