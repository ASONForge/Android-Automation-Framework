
# from appium.webdriver.common.appiumby import AppiumBy
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC


# def test_navigation(driver):

#     wait = WebDriverWait(driver, 20)

#     print("\n========== ZERO FIT NAVIGATION TEST ==========")

#     # Verify application is launched
#     assert driver.current_package == "com.crrepa.band.zerofit"

    
#     print("Application launched successfully!")

# # Verify notification popup is displayed
#     popup_message = wait.until(
#         EC.visibility_of_element_located(
#             (
#                 AppiumBy.XPATH,
#                 '//*[contains(@text, "ZERO Health wants to send you notifications")]'
#             )
#         )
#     )

#     assert popup_message.is_displayed()

#     print("Notification popup displayed successfully!")

#     # Click Not now
#     not_now_button = wait.until(
#         EC.element_to_be_clickable(
#             (
#                 AppiumBy.ID,
#                 "com.crrepa.band.zerofit:id/btn_not_now"
#             )
#         )
#     )

#     not_now_button.click()

#     # Click first bottom navigation item
#     bottom_navigation = wait.until(
#         EC.element_to_be_clickable((
#             AppiumBy.XPATH,
#             '(//android.widget.ImageView[@resource-id="com.crrepa.band.zerofit:id/iv_tab_item"])[1]'
#         ))
#     )
#     bottom_navigation.click()
#     print("Clicked first bottom navigation item!")
#     if driver.find_elements(AppiumBy.XPATH, '//*[@text="Not now"]'): driver.find_element(AppiumBy.XPATH, '//*[@text="Not now"]').click()
#     # Click second top tab
#     second_tab = wait.until(
#         EC.element_to_be_clickable((
#             AppiumBy.XPATH,
#             '//android.widget.HorizontalScrollView[@resource-id="com.crrepa.band.zerofit:id/tl_tab"]/android.widget.LinearLayout/android.widget.LinearLayout[2]/android.widget.RelativeLayout'
#         ))
#     )
#     second_tab.click()
#     print("Clicked second tab!")
#     if driver.find_elements(AppiumBy.XPATH, '//*[@text="Not now"]'): driver.find_element(AppiumBy.XPATH, '//*[@text="Not now"]').click()
#     # Click third top tab
#     third_tab = wait.until(
#         EC.element_to_be_clickable((
#             AppiumBy.XPATH,
#             '//android.widget.HorizontalScrollView[@resource-id="com.crrepa.band.zerofit:id/tl_tab"]/android.widget.LinearLayout/android.widget.LinearLayout[3]/android.widget.RelativeLayout'
#         ))
#     )
#     third_tab.click()
#     print("Clicked third tab!")
#     if driver.find_elements(AppiumBy.XPATH, '//*[@text="Not now"]'): driver.find_element(AppiumBy.XPATH, '//*[@text="Not now"]').click()
#     # Click fourth top tab
#     forth_tab = wait.until(
#         EC.element_to_be_clickable((
#             AppiumBy.XPATH,
#                 '//android.widget.HorizontalScrollView[@resource-id="com.crrepa.band.zerofit:id/tl_tab"]/android.widget.LinearLayout/android.widget.LinearLayout[4]/android.widget.RelativeLayout'
#             ))
#         )
#     forth_tab.click()
#     print("Clicked fourth tab!")
#     if driver.find_elements(AppiumBy.XPATH, '//*[@text="Not now"]'): driver.find_element(AppiumBy.XPATH, '//*[@text="Not now"]').click()
#     # Return to first top tab
#     first_tab = wait.until(
#         EC.element_to_be_clickable((
#             AppiumBy.XPATH,
#             '//android.widget.HorizontalScrollView[@resource-id="com.crrepa.band.zerofit:id/tl_tab"]/android.widget.LinearLayout/android.widget.LinearLayout[1]/android.widget.RelativeLayout'
#         ))
#     )
#     first_tab.click()
#     print("Returned to first tab!")

#     print("\nNavigation test completed!")



from pytest_bdd import scenarios

# Import step definitions so pytest-bdd registers them
from steps.navigation_steps import *

# Load feature scenarios
scenarios("../features/navigation.feature")
