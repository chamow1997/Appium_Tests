import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options

@pytest.fixture(scope="session")
def driver():
    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.device_name = "Android Emulator"
    options.app_package = "com.example.myapplication"
    options.app_activity = ".CreateAccountActivity"
    options.automation_name = "UiAutomator2"

    # 🔑 keep app open between tests
    options.no_reset = True
    options.full_reset = False
    options.set_capability("dontStopAppOnReset", True)

    driver = webdriver.Remote(
        "http://localhost:4723",
        options=options
    )

    driver.activate_app("com.example.myapplication")


    yield driver

    driver.quit()
