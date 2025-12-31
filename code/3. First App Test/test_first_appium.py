from appium import webdriver
from appium.options.android import UiAutomator2Options
import pytest


@pytest.fixture
def driver():
    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.device_name = "Android Emulator"
    options.automation_name = "UiAutomator2"

    options.app_package = "com.example.myapplication"
    options.app_activity = ".MainActivity"

    options.no_reset = True

    driver = webdriver.Remote(
        "http://127.0.0.1:4723",
        options=options
    )

    yield driver
    driver.quit()


def test_app_launches(driver):
    assert driver is not None
