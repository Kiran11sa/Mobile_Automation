
from src.mobile_framework.drivers.android.android_driver import (
    create_android_driver
)


class DriverFactory:

    @staticmethod
    def get_driver(platform, app_path):

        if platform.lower() == "android":
            return create_android_driver(app_path)

        elif platform.lower() == "ios":
            raise NotImplementedError(
                "iOS driver implementation will be added later."
            )

        else:
            raise ValueError(
                f"Unsupported platform: {platform}"
            )
