# Hybrid API + UI Test Framework (Python)

A test automation framework covering **Web UI** (Playwright) and **API** (requests) testing, built on pytest. It runs against two public demo systems, so it works out of the box with zero setup:

- **UI target:** [saucedemo.com](https://www.saucedemo.com) — an e-commerce demo site
- **API target:** [restful-booker](https://restful-booker.herokuapp.com) — a hotel-booking REST API

## Features

- **Page Object Model** with fluent transitions — actions return the next page object, so tests read like user journeys
- **Layered API client** — session reuse, request/response logging, timeouts and retries in one base class
- **Pydantic models as executable API contracts** — schema drift fails tests loudly, not just wrong status codes
- **Config via pydantic-settings** — override any value with a `.env` file or environment variables
- **Faker data factories** — unique data per run, safe for parallel execution
- **Allure reporting** with automatic screenshot-on-failure attachment
- **Parallel execution** (pytest-xdist) and marker-based suites (smoke / regression / ui / api)
- **GitHub Actions CI** pipeline included

## Quickstart

Requires Python 3.11+.

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
playwright install chromium
pytest -m smoke                  # fast critical-path checks
```

## Useful commands

| Command | What it does |
|---|---|
| `pytest` | run everything |
| `pytest -m api` | API tests only |
| `pytest -m ui --headed` | UI tests with a visible browser |
| `pytest -m "ui and smoke"` | combine markers |
| `pytest -n auto` | run in parallel across CPU cores |
| `allure serve allure-results` | open the interactive report ([Allure CLI](https://allurereport.org/docs/install/) required) |

## Project structure

```
├── config/
│   └── settings.py          # pydantic-settings config, .env-overridable
├── api/
│   ├── base_client.py       # session, logging, timeouts, retries
│   ├── booking_client.py    # restful-booker endpoints + token auth
│   └── models.py            # pydantic response contracts
├── pages/
│   ├── base_page.py
│   ├── login_page.py        # each page = locators + user actions
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
├── tests/
│   ├── api/test_booking_crud.py   # full CRUD + contract validation
│   └── ui/                        # login (pos/neg) + e2e checkout
├── utils/
│   ├── data_factory.py      # Faker builders (parallel-safe data)
│   └── logger.py            # file logging (console handled by pytest)
├── conftest.py              # fixtures + screenshot-on-failure hook
├── pytest.ini               # markers, logging, Allure, Playwright opts
├── requirements.txt
└── .github/workflows/ci.yml
```

## Design decisions (interview talking points)

- **Playwright over Selenium** — auto-waiting eliminates the `sleep()`/explicit-wait flakiness class; faster execution and built-in tracing. The page-object layer isolates this choice, so swapping drivers wouldn't touch the tests.
- **Page objects return page objects** — `login_page.login(...)` returns `InventoryPage`, encoding valid navigation paths in the type system and keeping tests declarative.
- **Assertions live in tests, not page objects** — pages expose locators and actions; tests decide what "correct" means. Exception: API status/schema checks in the `created_booking` fixture, which are preconditions, not test subjects.
- **Pydantic validation over status-code checks** — `Booking.model_validate(response.json())` verifies the whole contract in one line.
- **Data factories instead of static JSON** — every run generates unique records, which is what makes `pytest -n auto` safe.
- **Session-scoped API client** — authenticate once per run, reuse the token, keep TCP connections alive.
- **Test isolation with cleanup** — the `created_booking` fixture deletes what it creates; the delete test owns its own record.

## Extending this framework

Natural next steps to grow it: add `pytest-bdd` for Gherkin scenarios, Playwright's trace viewer for CI debugging, visual regression (e.g. `pytest-playwright` screenshots + pixelmatch), Dockerfile for containerized runs, or a second environment config to demonstrate env switching.

## Notes

- Restful Booker runs on a free dyno that sleeps when idle — the first API call may be slow; the base client retries gateway errors automatically.
- All credentials in `config/settings.py` are public demo credentials published by the target sites.
