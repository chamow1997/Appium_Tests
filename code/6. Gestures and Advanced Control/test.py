from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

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

    # ------------------ Long Press ------------------
    long_press_btn = wait.until(
        EC.presence_of_element_located((AppiumBy.ID, "com.example.myapplication:id/btn_long_press"))
    )
    driver.execute_script(
        "mobile: longClickGesture",
        {"elementId": long_press_btn.id, "duration": 2000}
    )

    # ------------------ Drag and Drop ------------------
    source = wait.until(
        EC.presence_of_element_located((AppiumBy.ID, "com.example.myapplication:id/btn_drag_source"))
    )
    target = wait.until(
        EC.presence_of_element_located((AppiumBy.ID, "com.example.myapplication:id/btn_drag_target"))
    )
    driver.execute_script(
        "mobile: dragGesture",
        {
            "elementId": source.id,
            "endX": target.location['x'] + target.size['width']//2,
            "endY": target.location['y'] + target.size['height']//2},
    )

    # ------------------ Scroll ------------------
    scroll_view = wait.until(
        EC.presence_of_element_located((AppiumBy.ID, "com.example.myapplication:id/scroll_view"))
    )
    driver.execute_script(
        "mobile: scrollGesture",
        {
            "elementId": scroll_view.id,
            "direction": "down",
            "percent": 0.8
        }
    )

    # ------------------ Keyboard ------------------
    input_field = wait.until(
        EC.presence_of_element_located((AppiumBy.ID, "com.example.myapplication:id/input_field"))
    )
    input_field.click()
    input_field.send_keys("Hello Appium!")
    driver.hide_keyboard()

    time.sleep(2)
    driver.quit()
