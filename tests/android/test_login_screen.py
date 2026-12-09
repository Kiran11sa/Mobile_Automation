import time
from pathlib import Path

from appium.webdriver.common.appiumby import AppiumBy

from src.mobile_framework.drivers.android.android_driver import (
    create_android_driver
)


def test_valid_login():

    app_path = (
        Path(__file__).resolve().parents[2]
        / "resources"
        / "apps"
        / "android"
        / "mda-2.3.0-27.apk"
    )

    driver = create_android_driver(app_path)

    try:
        # Step 1: Open application menu
        time.sleep(5)
        menu_button = driver.find_element(
            AppiumBy.ACCESSIBILITY_ID,
            "View menu"
        )
        menu_button.click()
        time.sleep(5)
        # Step 2: Navigate to Login screen
        login_option = driver.find_element(
            AppiumBy.ACCESSIBILITY_ID,
            "Login Menu Item"
        )
        login_option.click()
        time.sleep(5)
        # Step 3: Enter username
        username = driver.find_element(
            AppiumBy.ID,
            "com.saucelabs.mydemoapp.android:id/nameET"
        )
        username.send_keys("bod@example.com")

        # Step 4: Enter password
        password = driver.find_element(
            AppiumBy.ID,
            "com.saucelabs.mydemoapp.android:id/passwordET"
        )
        password.send_keys("10203040")

        # Step 5: Click Login
        login_button = driver.find_element(
            AppiumBy.ID,
            "com.saucelabs.mydemoapp.android:id/loginBtn"
        )
        login_button.click()

        # Step 6: Verify login result
        print("Current screen after login:")
        page_source = driver.page_source

        output_file = Path("reports/after_login.xml")
        output_file.parent.mkdir(parents=True, exist_ok=True)
        output_file.write_text(page_source, encoding="utf-8")

        print("After-login screen captured!")
        print(driver.page_source)

    finally:
        driver.quit()
