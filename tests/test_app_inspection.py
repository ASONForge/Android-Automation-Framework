from selenium.webdriver.support.ui import WebDriverWait


def test_inspect_app(driver):

    print("\nWaiting for ZeroFit to load...")

    wait = WebDriverWait(driver, 30)

    wait.until(
        lambda d: d.current_activity !=
        "com.crrepa.band.my.SplashActivity"
    )

    print("\n========== APP INFORMATION ==========")

    print("Current Package:", driver.current_package)
    print("Current Activity:", driver.current_activity)

    print("\n========== PAGE SOURCE ==========")

    print(driver.page_source)