from appium import webdriver
from appium.webdriver.common.appiumby import AppiumBy
from appium.options.android import UiAutomator2Options
import time

def test_click_button():
    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.device_name = "Android Emulator"
    options.app_package = "com.example.myapplication"
    options.app_activity = ".MainActivity"
    options.automation_name = "UiAutomator2"

    driver = webdriver.Remote(
        command_executor="http://localhost:4723",
        options=options
    )

    time.sleep(2)  # wait for UI to load

    # ✅ Find button by accessibility id (contentDescription)
    button = driver.find_element(AppiumBy.ACCESSIBILITY_ID, "myButton")
    button.click()
    print("Button clicked!")

    driver.quit()
