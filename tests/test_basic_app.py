import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options
from config import BROWSERSTACK_USERNAME, BROWSERSTACK_ACCESS_KEY, caps

def test_launch_app():
    options = UiAutomator2Options()
    
    # Set all capabilities from your config
    for key, value in caps.items():
        options.set_capability(key, value)

    driver = webdriver.Remote(
        command_executor=f"https://{BROWSERSTACK_USERNAME}:{BROWSERSTACK_ACCESS_KEY}@hub-cloud.browserstack.com/wd/hub",
        options=options
    )

    # Example: check if app launches by getting current activity (Android)
    print("Current activity:", driver.current_activity)
    driver.quit()
