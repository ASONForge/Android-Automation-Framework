
from pytest_bdd import scenarios, given, when, then, parsers
from pages.navigation_page import NavigationPage


scenarios("../features/navigation.feature")


@given("the ZeroFit application is launched")
def application_launched(driver):
    assert driver.current_package == "com.crrepa.band.zerofit"
    navigation_page = NavigationPage(driver)
    navigation_page.verify_notification_popup()
    navigation_page.click_not_now_button()


@when("the user clicks the first bottom navigation item")
def click_bottom_navigation(driver):
    NavigationPage(driver).click_bottom_navigation()


@when("the user navigates to the second tab")
def navigate_second_tab(driver):
    NavigationPage(driver).click_second_tab()


@when("the user navigates to the third tab")
def navigate_third_tab(driver):
    NavigationPage(driver).click_third_tab()


@when("the user navigates to the fourth tab")
def navigate_fourth_tab(driver):
    NavigationPage(driver).click_fourth_tab()


@when("the user returns to the first tab")
def return_first_tab(driver):
    NavigationPage(driver).click_first_tab()


@then("the navigation flow should complete successfully")
def navigation_completed(driver):
    assert driver.current_package == "com.crrepa.band.zerofit"
