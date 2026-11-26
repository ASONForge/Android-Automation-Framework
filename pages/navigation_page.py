
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class NavigationPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    # Locators
    BOTTOM_NAVIGATION = (
        AppiumBy.XPATH,
        '(//android.widget.ImageView[@resource-id="com.crrepa.band.zerofit:id/iv_tab_item"])[1]'
    )

    SECOND_TAB = (
        AppiumBy.XPATH,
        '//android.widget.HorizontalScrollView[@resource-id="com.crrepa.band.zerofit:id/tl_tab"]/android.widget.LinearLayout/android.widget.LinearLayout[2]/android.widget.RelativeLayout'
    )

    THIRD_TAB = (
        AppiumBy.XPATH,
        '//android.widget.HorizontalScrollView[@resource-id="com.crrepa.band.zerofit:id/tl_tab"]/android.widget.LinearLayout/android.widget.LinearLayout[3]/android.widget.RelativeLayout'
    )

    FOURTH_TAB = (
        AppiumBy.XPATH,
        '//android.widget.HorizontalScrollView[@resource-id="com.crrepa.band.zerofit:id/tl_tab"]/android.widget.LinearLayout/android.widget.LinearLayout[4]/android.widget.RelativeLayout'
    )

    FIRST_TAB = (
        AppiumBy.XPATH,
        '//android.widget.HorizontalScrollView[@resource-id="com.crrepa.band.zerofit:id/tl_tab"]/android.widget.LinearLayout/android.widget.LinearLayout[1]/android.widget.RelativeLayout'
    )

    NOTIFICATION_POPUP = (
        AppiumBy.XPATH,
        '//*[contains(@text, "ZERO Health wants to send you notifications")]'
    )

    NOT_NOW = (
        AppiumBy.ID,
        "com.crrepa.band.zerofit:id/btn_not_now"
    )

    # Reusable methods
    def verify_notification_popup(self):
        popup_message = self.wait.until(
            EC.visibility_of_element_located(self.NOTIFICATION_POPUP)
        )
        assert popup_message.is_displayed()

    def click_not_now_button(self):
        self.click_element(self.NOT_NOW)

    def handle_not_now_popup(self):
        popup = self.driver.find_elements(*self.NOT_NOW)

        if popup:
            popup[0].click()

    def click_element(self, locator):
        element = self.wait.until(
            EC.element_to_be_clickable(locator)
        )
        element.click()
        self.handle_not_now_popup()

    def click_bottom_navigation(self):
        self.click_element(self.BOTTOM_NAVIGATION)

    def click_second_tab(self):
        self.click_element(self.SECOND_TAB)

    def click_third_tab(self):
        self.click_element(self.THIRD_TAB)

    def click_fourth_tab(self):
        self.click_element(self.FOURTH_TAB)

    def click_first_tab(self):
        self.click_element(self.FIRST_TAB)
