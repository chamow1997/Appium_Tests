from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_appium_gestures():
    # ------------------ Setup ------------------
    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.device_name = "Android Emulator"
    options.app_package = "com.example.myapplication"
    options.app_activity = ".MainActivity"
    options.automation_name = "UiAutomator2"

    driver = webdriver.Remote("http://localhost:4723", options=options)

    wait = WebDriverWait(driver, 20)

    # -------------------------------
    # 1️⃣ App reset
    # -------------------------------
    driver.reset()
    print("App reset done")

    # -------------------------------
    # 2️⃣ Handle permission dialog
    # -------------------------------
    wait.until(
        EC.element_to_be_clickable(
            (AppiumBy.ID, "com.example.appiumdemo:id/btnPermission")
        )
    ).click()

    try:
        wait.until(
            EC.element_to_be_clickable(
                (AppiumBy.ID,
                "com.android.permissioncontroller:id/permission_allow_button")
            )
        ).click()
        print("Permission allowed")
    except:
        print("Permission dialog not shown")

    # -------------------------------
    # 3️⃣ Background app
    # -------------------------------
    driver.background_app(5)
    driver.activate_app("com.example.myapplication")
    print("App backgrounded and restored")

    # -------------------------------
    # 4️⃣ Open WebView
    # -------------------------------
    wait.until(
        EC.element_to_be_clickable(
            (AppiumBy.ID, "com.example.myapplication:id/btnWebView")
        )
    ).click()

    # -------------------------------
    # 5️⃣ Switch context (wait for WEBVIEW)
    # -------------------------------
    wait.until(lambda d: len(d.contexts) > 1)

    for ctx in driver.contexts:
        if "WEBVIEW" in ctx:
            driver.switch_to.context(ctx)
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

    print("WebView interaction done")

    # Switch back to Native
    driver.switch_to.context("NATIVE_APP")

    # -------------------------------
    # 7️⃣ App uninstall (optional)
    # -------------------------------
    driver.remove_app("com.example.myapplication")

    driver.quit()
