
def test_launch_application(driver):

    assert driver.current_package == (
        "com.saucelabs.mydemoapp.android"
    )

    print("Application launched successfully!")
