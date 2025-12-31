from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

def wait_for_visible(driver, element_id, timeout=15):
    return WebDriverWait(driver, timeout).until(
        EC.visibility_of_element_located((By.ID, element_id))
    )

def wait_for_clickable(driver, element_id, timeout=15):
    return WebDriverWait(driver, timeout).until(
        EC.element_to_be_clickable((By.ID, element_id))
    )

def wait_for_activity(driver, activity_name, timeout=15):
    WebDriverWait(driver, timeout).until(
        lambda d: d.current_activity == activity_name
    )
