"""BasePage — shared page actions inherited by every Page Object.

Explicit waits live here so no test uses time.sleep(). All page objects get
reliable find/click/type helpers for free.
"""

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from utils.config import Config


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Config.EXPLICIT_WAIT)

    def open(self, url):
        """Open the specified URL."""
        self.driver.get(url)

    def find(self, locator):
        """Wait until the element is present, then return it."""
        return self.wait.until(
            EC.presence_of_element_located(locator)
        )

    def click(self, locator):
        """Wait until the element is clickable, then click it."""
        element = self.wait.until(
            EC.element_to_be_clickable(locator)
        )
        element.click()

    def type(self, locator, text):
        """Wait until the element is clickable, clear it, and enter text."""

        element = self.wait.until(
            EC.element_to_be_clickable(locator)
        )

        element.clear()

        # Re-locate the element in case the DOM refreshed after clear()
        element = self.wait.until(
            EC.element_to_be_clickable(locator)
        )

        element.send_keys(text)

    def is_visible(self, locator):
        """Return True if the element becomes visible."""
        try:
            self.wait.until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except Exception:
            return False

    def title(self):
        """Return the current page title."""
        return self.driver.title