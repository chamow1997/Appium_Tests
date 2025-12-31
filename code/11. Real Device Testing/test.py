from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_appium_gestures():
    APP_ID = "com.example.myapplication"

    # ------------------ Setup ------------------
    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.device_name = "Redmi device"
    options.udid = "jbonl7ylbeqwusiv"
    options.app_package = APP_ID
    options.app_activity = ".MainActivity"
    options.automation_name = "UiAutomator2"
    options.set_capability("disableHiddenApiPolicy", True)
    options.set_capability("skipDeviceInitialization", True)
    options.set_capability("skipServerInstallation", False)
    options.set_capability("ignoreHiddenApiPolicyError", True)
    options.no_reset = True
    options.new_command_timeout = 300


    driver = webdriver.Remote(
        command_executor="http://localhost:4723",
        options=options
    )

    # Make sure we are in native context
    driver.switch_to.context("NATIVE_APP")

    wait = WebDriverWait(driver, 20)

    # -------------------------------
    # Click load button
    # -------------------------------
    btn_load = wait.until(
        EC.element_to_be_clickable(
            (AppiumBy.ID, f"{APP_ID}:id/btnLoad")
        )
    )