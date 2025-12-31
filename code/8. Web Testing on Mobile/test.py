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
    options.chromedriver_autodownload = True  # Automatically download matching ChromeDriver

    driver = webdriver.Remote(
        command_executor="http://localhost:4723",
        options=options
    )

    wait = WebDriverWait(driver, 30)

    # ------------------ STEP 1: NATIVE CONTEXT ------------------
    print("Current context:", driver.current_context)
    print("Available contexts:", driver.contexts)

    # ------------------ STEP 2: WAIT FOR WEBVIEW ------------------
    wait.until(lambda d: len(d.contexts) > 1)

    webview_context = None
    for context in driver.contexts:
        if "WEBVIEW" in context:
            webview_context = context
            break

    if not webview_context:
        raise Exception("❌ WEBVIEW context not found")

    # ------------------ STEP 3: SWITCH TO WEBVIEW ------------------
    driver.switch_to.context(webview_context)
    print("Switched to:", driver.current_context)

    # ------------------ STEP 4: WEB INTERACTION ------------------
    # Wikipedia homepage body
    wait.until(
        EC.presence_of_element_located(
            (AppiumBy.CSS_SELECTOR, "body")
        )
    )

    # ------------------ STEP 5: BACK TO NATIVE ------------------
    driver.switch_to.context("NATIVE_APP")
    print("Back to native")

    driver.quit()