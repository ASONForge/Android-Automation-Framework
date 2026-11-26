
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_notification_popup(driver):

    wait = WebDriverWait(driver, 20)

    # Verify notification popup is displayed
    popup_message = wait.until(
        EC.visibility_of_element_located(
            (
                AppiumBy.XPATH,
                '//*[contains(@text, "ZERO Health wants to send you notifications")]'
            )
        )
    )

    assert popup_message.is_displayed()

    print("Notification popup displayed successfully!")

    # Click Not now
    not_now_button = wait.until(
        EC.element_to_be_clickable(
            (
                AppiumBy.ID,
                "com.crrepa.band.zerofit:id/btn_not_now"
            )
        )
    )

    not_now_button.click()

    print("Clicked Not now successfully!")
