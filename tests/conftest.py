
import pytest
from pathlib import Path

from src.mobile_framework.drivers.android.android_driver import (
    create_android_driver
)
from src.mobile_framework.drivers.driver_factory import DriverFactory
from src.mobile_framework.logging.logger import configure_logger
# from src.mobile_framework.logging.logger import get_logger
#
#
def pytest_configure(config):
    platform = config.getoption("--platform")

    configure_logger(platform=platform)

def pytest_addoption(parser):

    parser.addoption(
        "--platform",
        action="store",
        default="android",
        choices=["android", "ios"],
        help="Select mobile platform: android or ios"
    )

    parser.addoption(
        "--app",
        action="store",
        default=None,
        help="Path to mobile application"
    )
    parser.addoption(
        "--screenshot-dir",
        action="store",
        default="screenshots",
        help="Directory to save failure screenshots"
    )


@pytest.fixture(scope="session")
def platform(request):
    return request.config.getoption("--platform")


@pytest.fixture(scope="session")
def app_path(request, platform):

    custom_app = request.config.getoption("--app")

    if custom_app:
        return Path(custom_app).resolve()

    if platform == "android":
        return (
            Path(__file__).resolve().parents[1]
            / "resources"
            / "apps"
            / "android"
            / "mda-2.3.0-27.apk"
        )

    raise NotImplementedError(
        "iOS driver configuration will be added separately."
    )


@pytest.fixture
def driver(platform, app_path):

    mobile_driver = DriverFactory.get_driver(
        platform=platform,
        app_path=app_path
    )

    yield mobile_driver

    mobile_driver.quit()


# import pytest
import allure
# from pathlib import Path

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:

        driver = item.funcargs.get("driver")

        if driver:
            screenshot_dir = Path(
                item.config.getoption("--screenshot-dir")
            )

            screenshot_dir.mkdir(
                parents=True,
                exist_ok=True
            )

            screenshot_path = (
                screenshot_dir / f"{item.name}.png"
            )

            driver.save_screenshot(str(screenshot_path))

            allure.attach.file(
                str(screenshot_path),
                name=f"{item.name}_failure",
                attachment_type=allure.attachment_type.PNG
            )
