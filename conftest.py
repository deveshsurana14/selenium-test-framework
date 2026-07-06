"""Pytest fixtures — driver lifecycle managed in one place.

The `driver` fixture creates a browser before a UI test and quits it after,
so no test has to manage setup/teardown itself. API tests don't request it,
so they run with no browser at all.
"""
import os
import sys
import pytest

# Make project modules importable
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from utils.driver_factory import get_driver


@pytest.fixture
def driver():
    """Provide a fresh WebDriver per UI test, then tear it down."""
    drv = get_driver()
    yield drv
    drv.quit()
