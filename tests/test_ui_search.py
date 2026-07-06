"""UI tests driven through the Page Object Model.

Each test reads like a scenario (Given/When/Then) and calls page methods —
no raw Selenium calls, no locators, no sleeps.
"""
import pytest

from pages.search_page import SearchPage


@pytest.mark.ui
def test_search_returns_results(driver):
    """
    Given a user is on the search page
    When they search for 'Selenium testing framework'
    Then search results are displayed
    """
    page = SearchPage(driver).load()
    page.search("Selenium testing framework")
    assert page.has_results(), "Expected search results to be displayed"


@pytest.mark.ui
def test_search_page_title(driver):
    """
    Given a user opens the search page
    Then the page title is not empty
    """
    page = SearchPage(driver).load()
    assert page.title(), "Expected a non-empty page title"
