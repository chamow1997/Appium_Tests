from utils.wait_utils import (
    wait_for_visible,
    wait_for_clickable,
    wait_for_activity
)
import pytest
from utils.assert_utils import assert_activity

@pytest.mark.order(2)
def test_login(driver):
    wait_for_activity(driver, ".LoginActivity")

    wait_for_visible(
        driver,
        "com.example.myapplication:id/etLoginUser"
    ).send_keys("testuser")

    wait_for_visible(
        driver,
        "com.example.myapplication:id/etLoginPass"
    ).send_keys("password123")

    wait_for_clickable(
        driver,
        "com.example.myapplication:id/btnLogin"
    ).click()

    assert_activity(driver, ".HomeActivity")
