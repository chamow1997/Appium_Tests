from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_appium_compose_demo():
    # 1️⃣ Setup Appium options
    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.device_name = "Android Emulator"
    options.app_package = "com.example.myapplication"  # From your code
    options.app_activity = ".MainActivity"
    options.automation_name = "UiAutomator2"

    driver = webdriver.Remote("http://localhost:4723", options=options)
    wait = WebDriverWait(driver, 20)

    try:
        # 2️⃣ Typing text
        input_field = wait.until(
            EC.presence_of_element_located((AppiumBy.ACCESSIBILITY_ID, "inputField"))
        )
        input_field.send_keys("Hello Appium")
        input_field.clear()
        input_field.send_keys("Final Text")

        # 3️⃣ Click button
        submit_button = wait.until(
            EC.presence_of_element_located((AppiumBy.ACCESSIBILITY_ID, "submitButton"))
        )
        submit_button.click()

        # 4️⃣ Select from dropdown
        dropdown = wait.until(
            EC.presence_of_element_located((AppiumBy.ACCESSIBILITY_ID, "dropdown"))
        )
        dropdown.click()

        # Option selection without XPath (more stable)
        option_2 = wait.until(
            EC.presence_of_element_located((AppiumBy.ANDROID_UIAUTOMATOR,
                                            'new UiSelector().text("Option 2")'))
        )
        option_2.click()

        # 5️⃣ Scroll to list item 15
        driver.find_element(
            AppiumBy.ANDROID_UIAUTOMATOR,
            'new UiScrollable(new UiSelector().scrollable(true))'
            '.scrollIntoView(new UiSelector().description("listItem15"))'
        )
        item15 = wait.until(
            EC.presence_of_element_located((AppiumBy.ACCESSIBILITY_ID, "listItem15"))
        )
        print("Found:", item15.text)

        # 6️⃣ Assertions
        assert input_field.text == "Final Text"
        assert option_2.text == "Option 2"

    finally:
        driver.quit()
