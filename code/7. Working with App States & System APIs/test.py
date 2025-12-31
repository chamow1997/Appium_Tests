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

    options.chromedriver_autodownload = True

    driver = webdriver.Remote(
        command_executor="http://localhost:4723",
        options=options
    )

    wait = WebDriverWait(driver, 20)

    # -------------------------------
    # 1️⃣ TRUE APP RESET (Appium 2.x)
    # -------------------------------
    driver.execute_script(
        "mobile: clearApp",
        {"appId": APP_ID}
    )
    driver.activate_app(APP_ID)
    print("App data cleared & app launched")

    # -------------------------------
    # 2️⃣ Handle permission dialog
    # -------------------------------
    wait.until(
        EC.element_to_be_clickable(
            (AppiumBy.ID, f"{APP_ID}:id/btnPermission")
        )
    ).click()

    try:
        wait.until(
            EC.element_to_be_clickable(
                (
                    AppiumBy.ID,
                    "com.android.permissioncontroller:id/permission_allow_button"
                )
            )
        ).click()
        print("Permission allowed")
    except Exception:
        print("Permission dialog not shown")

    # -------------------------------
    # 3️⃣ Background app
    # -------------------------------
    driver.background_app(5)
    driver.activate_app(APP_ID)
    print("App backgrounded & restored")

    # -------------------------------
    # 4️⃣ Open WebView
    # -------------------------------
    wait.until(
        EC.element_to_be_clickable(
            (AppiumBy.ID, f"{APP_ID}:id/btnWebView")
        )
    ).click()

    # -------------------------------
    # 5️⃣ Switch to WEBVIEW (wait-based)
    # -------------------------------
    wait.until(lambda d: len(d.contexts) > 1)

    for context in driver.contexts:
        if "WEBVIEW" in context:
            driver.switch_to.context(context)
            break

    print("Switched to WebView")

    # -------------------------------
    # 6️⃣ Web interaction
    # -------------------------------
    wait.until(
        EC.presence_of_element_located(
            ("css selector", "body")
        )
    ).click()

    # Switch back to native
    driver.switch_to.context("NATIVE_APP")

    # -------------------------------
    # 7️⃣ Cleanup
    # -------------------------------
    driver.quit()
