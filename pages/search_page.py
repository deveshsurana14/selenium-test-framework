"""SearchPage — an example Page Object.

All locators and page-specific actions for the search page live here. Tests
never touch raw locators; they call search() and read results. If the page's
HTML changes, only this file changes.
"""
from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from utils.config import Config


class SearchPage(BasePage):
    # Locators — the only place these strings should ever appear
    SEARCH_BOX = (By.NAME, "search")
    RESULTS = (By.CSS_SELECTOR, ".mw-search-result-heading, .mw-search-results li")

    def load(self):
        self.open(Config.UI_BASE_URL)
        return self

    def search(self, term):
        """Type a query and submit it."""
        self.type(self.SEARCH_BOX, term)
        box = self.find(self.SEARCH_BOX)
        box.submit()
        return self

    def has_results(self):
        """Return True if at least one result is displayed."""
        return self.is_visible(self.RESULTS)
