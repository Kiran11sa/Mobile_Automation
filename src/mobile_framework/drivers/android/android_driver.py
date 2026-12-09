
from appium import webdriver
from appium.options.android import UiAutomator2Options


def create_android_driver(app_path):

    capabilities = {
        "platformName": "Android",
        "automationName": "UiAutomator2",
        "deviceName": "Android Emulator",
        "udid": "emulator-5554",
        "app": str(app_path),
        "autoGrantPermissions": True
    }

    options = UiAutomator2Options()
    options.load_capabilities(capabilities)

    driver = webdriver.Remote(
        "http://127.0.0.1:4723",
        options=options
    )

    return driver
