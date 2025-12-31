from utils.wait_utils import wait_for_visible, wait_for_clickable
import pytest
from utils.assert_utils import assert_activity

@pytest.mark.order(1)
def test_create_account(driver):
    wait_for_visible(
        driver,
        "com.example.myapplication:id/etUsername"
    ).send_keys("testuser")

    wait_for_visible(
        driver,
        "com.example.myapplication:id/etPassword"
    ).send_keys("password123")

    assert_activity(driver, ".CreateAccountActivity")

    wait_for_clickable(
        driver,
        "com.example.myapplication:id/btnCreateAccount"
    ).click()
    
    assert_activity(driver, ".LoginActivity")
