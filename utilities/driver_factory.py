from appium import webdriver
from appium.options.android import UiAutomator2Options

from config.config import (
    APPIUM_SERVER_URL,
    PLATFORM_NAME,
    AUTOMATION_NAME,
    DEVICE_NAME,
    UDID,
    PLATFORM_VERSION,
     APP_PACKAGE,
    APP_ACTIVITY
)


def create_driver():

    options = UiAutomator2Options()

    options.platform_name = PLATFORM_NAME
    options.automation_name = AUTOMATION_NAME
    options.device_name = DEVICE_NAME
    options.udid = UDID
    options.platform_version = PLATFORM_VERSION

    # Application Configuration
    options.app_package = APP_PACKAGE
    options.app_activity = APP_ACTIVITY

    options.no_reset = True
    
    driver = webdriver.Remote(
        command_executor=APPIUM_SERVER_URL,
        options=options
    )

    return driver