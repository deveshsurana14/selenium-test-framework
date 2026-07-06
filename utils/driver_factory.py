"""WebDriver factory — centralises driver creation so tests never build their own.

Keeping this in one place means switching browsers, adding headless flags, or
changing driver options happens once, not in every test.
"""
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions

from utils.config import Config


def get_driver():
    """Return a configured WebDriver based on Config (browser + headless)."""
    browser = Config.BROWSER.lower()

    if browser == "chrome":
        options = ChromeOptions()
        if Config.HEADLESS:
            options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--window-size=1920,1080")
        driver = webdriver.Chrome(options=options)

    elif browser == "firefox":
        options = FirefoxOptions()
        if Config.HEADLESS:
            options.add_argument("--headless")
        driver = webdriver.Firefox(options=options)

    else:
        raise ValueError(f"Unsupported browser: {browser}")

    driver.implicitly_wait(Config.IMPLICIT_WAIT)
    return driver
