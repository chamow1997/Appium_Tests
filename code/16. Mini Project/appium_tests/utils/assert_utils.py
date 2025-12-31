from selenium.webdriver.support.ui import WebDriverWait

def assert_activity(driver, expected_activity, timeout=10):
    WebDriverWait(driver, timeout).until(
        lambda d: d.current_activity == expected_activity
    )
    assert driver.current_activity == expected_activity, (
        f"Expected {expected_activity}, "
        f"but was {driver.current_activity}"
    )

def assert_element_displayed(element):
    assert element.is_displayed(), "Expected element to be visible"
