from utils.wait_utils import wait_for_activity, wait_for_clickable
import pytest
from utils.assert_utils import assert_element_displayed


@pytest.mark.order(3)
def test_home(driver):
    wait_for_activity(driver, ".HomeActivity")
    

    btn = wait_for_clickable(
        driver,
        "com.example.myapplication:id/btnAction"
    )

    assert_element_displayed(btn)

    btn.click()
