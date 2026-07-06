# Selenium Test Automation Framework (Python + Pytest + Page Object Model)

A modular, reusable UI **and** API test-automation framework built to mirror the
kind of structure used on real QA engineering teams — Page Object Model, a reusable
WebDriver factory, config-driven test data, BDD-style scenarios, and HTML reporting.

Built to demonstrate SDET fundamentals: framework design, reusability, clear
separation of concerns, and CI-ready execution.

## Why this framework is structured the way it is

Test automation fails when scripts hard-code locators, duplicate setup, and mix
"what to test" with "how to drive the browser." This framework separates those:

| Layer | Responsibility |
|---|---|
| `pages/` | **Page Object Model** — one class per page; locators + page actions live here, not in tests |
| `tests/` | Test logic only — reads like a spec, calls page methods, asserts outcomes |
| `utils/` | Reusable WebDriver factory, config loader, API client, custom waits |
| `reports/` | Generated HTML test reports (pytest-html) |
| `conftest.py` | Pytest fixtures — driver setup/teardown, runs once, shared across tests |

If a locator changes, you fix it in **one** page object — every test that uses it
is fixed. That is the core value of POM.

## Tech stack

- **Python** + **pytest** — test runner and assertions
- **Selenium WebDriver** — UI automation
- **Page Object Model** — design pattern for maintainability
- **requests** — API-based test automation (fast, no browser)
- **pytest-html** — HTML reporting
- **BDD-style** test naming (Given/When/Then in docstrings)
- CI-ready: single `pytest` command, headless Chrome

## Project structure

```
selenium-test-framework/
├── conftest.py            # Pytest fixtures (driver lifecycle)
├── pytest.ini             # Pytest + reporting config
├── requirements.txt
├── pages/
│   ├── base_page.py       # Shared page actions + explicit waits
│   └── search_page.py     # Example Page Object (DuckDuckGo search)
├── tests/
│   ├── test_ui_search.py  # UI tests via Page Object Model
│   └── test_api.py        # API tests (REST/JSON validation)
├── utils/
│   ├── driver_factory.py  # WebDriver factory (headless/headed, cross-browser ready)
│   ├── config.py          # Config-driven base URLs / settings
│   └── api_client.py      # Reusable REST client
└── reports/               # Generated HTML reports
```

## How to run

```bash
pip install -r requirements.txt

# Run everything with an HTML report
pytest

# Run only UI tests
pytest tests/test_ui_search.py

# Run only API tests (no browser needed)
pytest tests/test_api.py

# Report is written to reports/report.html
```

## What each test demonstrates

**UI (`test_ui_search.py`)** — drives a real browser through the Page Object layer:
opens a page, performs a search, and asserts results appear. Shows POM, explicit
waits (no flaky `sleep`), and clean separation of test vs. page logic.

**API (`test_api.py`)** — validates a public REST API: status codes, JSON schema/
fields, and response content. Mirrors the "REST / JSON / API-based automation"
requirement common in SDET roles, and runs in milliseconds with no browser.

## Mapping to SDET job requirements

| JD requirement | Where it's shown |
|---|---|
| Standard automation framework (POM) | `pages/` + `conftest.py` |
| Selenium | `pages/`, `tests/test_ui_search.py` |
| BDD / Gherkin-style | Given/When/Then docstrings in tests |
| Python | entire framework |
| SQL / RDBMS | (extendable via `utils/` DB helper) |
| REST / JSON / API automation | `tests/test_api.py`, `utils/api_client.py` |
| Test cases + reports | pytest-html output in `reports/` |
| Ownership of user stories → script → execute | each test = one scenario, self-contained |

## Next steps (roadmap noted for interviews)

- Add Cucumber/Gherkin `.feature` files with `pytest-bdd` for full BDD.
- Add a Jenkins/GitHub Actions pipeline stage to run on every push.
- Add cross-browser (Firefox/Edge) via the existing driver factory.
- Add a SQL validation layer to assert DB state after UI actions.
