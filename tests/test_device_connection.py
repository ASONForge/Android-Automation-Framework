def test_android_device_connection(driver):

    print("Android device connected successfully!")

    assert driver.session_id is not None

    print(f"Appium Session ID: {driver.session_id}")
    print(f"Device Model: {driver.capabilities.get('deviceModel')}")
    print(f"Android Version: {driver.capabilities.get('platformVersion')}")

    # Verify ZeroFit application
    current_package = driver.current_package

    print(f"Current App Package: {current_package}")

    assert current_package == "com.crrepa.band.zerofit"