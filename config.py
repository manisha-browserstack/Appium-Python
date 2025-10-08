BROWSERSTACK_USERNAME = "browserstack_username"
BROWSERSTACK_ACCESS_KEY = "browserstack_key"

caps = {
    "platformName": "Android",
    "deviceName": "Google Pixel 7",
    "app": "bs://a44f7be68cab8c7f6d3528335b3ba62782f6c6eb",  # Upload your .apk on BrowserStack to get this
    "automationName": "UiAutomator2",
    "browserstack.debug": True,
}
