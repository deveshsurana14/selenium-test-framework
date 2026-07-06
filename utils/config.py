"""Config-driven settings so URLs and options aren't hard-coded in tests."""
import os


class Config:
    # Base URLs (override via environment variables in CI)
    UI_BASE_URL = os.getenv("UI_BASE_URL", "https://www.wikipedia.org")
    API_BASE_URL = os.getenv("API_BASE_URL", "https://jsonplaceholder.typicode.com")

    # WebDriver options
    HEADLESS = os.getenv("HEADLESS", "true").lower() == "true"
    BROWSER = os.getenv("BROWSER", "chrome")

    # Timeouts (seconds)
    IMPLICIT_WAIT = 5
    EXPLICIT_WAIT = 15
