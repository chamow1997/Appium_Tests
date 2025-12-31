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
    options.device_name = "Android Emulator"
    options.app_package = APP_ID
    options.app_activity = ".MainActivity"
    options.automation_name = "UiAutomator2"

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
    btn_load.click()

    # -------------------------------
    # Wait for ProgressBar to disappear
    # -------------------------------
    wait.until(
        EC.invisibility_of_element_located(
            (AppiumBy.ID, f"{APP_ID}:id/progress")
        )
    )

    # -------------------------------
    # Wait for TextView to exist
    # -------------------------------
    txt_result = wait.until(
        EC.presence_of_element_located(
            (AppiumBy.ID, f"{APP_ID}:id/txtResult")
        )
    )

    # -------------------------------
    # Final assertion
    # -------------------------------
    assert txt_result.is_displayed()

    driver.quit()
