# API Automation with Python, Requests and Pytest

REST API test automation against the free public practice API [JSONPlaceholder](https://jsonplaceholder.typicode.com), built with **Python**, **requests**, **Pytest** and **jsonschema**.

This is a practice project. It does not use any client or employer data.

## What is covered (29 tests)

| Area | Checks |
|------|--------|
| Posts (read) | list size, get by id (parametrized), filter by userId, comments of a post, content type, response time |
| Posts (write) | create (POST), replace (PUT), partial update (PATCH), delete (DELETE) |
| Users | list, get by id, unique emails, posts and todos of a user |
| Contract | JSON-schema validation for posts, comments and users |
| Negative | 404 for unknown post, user and endpoint, empty result for a filter with no match |

## Project structure

```
api/        ApiClient (requests.Session wrapper with timeout and logging) + PostsApi, UsersApi
schemas/    JSON schemas used for contract checks
tests/      Test files + conftest.py (session-scoped fixtures)
utils/      Config (base URL, timeout, max response time)
.github/    GitHub Actions workflow (runs on push and every weekday morning)
```

## Design choices

- **API layer separate from tests**: tests call `posts_api.get_post(1)`, not raw URLs, so an endpoint change is fixed in one place.
- **One shared session** for connection reuse and common headers.
- **Schema validation** catches missing fields and wrong types that a status-code check would miss.
- **Markers** (`smoke`, `regression`, `negative`, `schema`) to run the right slice.
- **HTML report** at `reports/report.html` after every run.

JSONPlaceholder is a fake API: write calls (POST, PUT, PATCH, DELETE) return realistic responses but do not change the stored data. The tests assert on those responses.

## Setup

```bash
git clone https://github.com/Archana2385293/api-automation-pytest-requests.git
cd api-automation-pytest-requests
python -m venv venv
venv\Scripts\activate        # Windows (on Mac/Linux: source venv/bin/activate)
pip install -r requirements.txt
```

## Running the tests

```bash
pytest                       # everything
pytest -m smoke              # quick health checks
pytest -m "negative or schema"
pytest tests/test_users.py   # one file
```

Point it at another environment:

```bash
BASE_URL=https://jsonplaceholder.typicode.com pytest
```

## Continuous integration

`.github/workflows/tests.yml` runs the suite on every push and on weekday mornings, and uploads the HTML report.

## Author

Archana Goud, QA Automation Engineer, Hyderabad.
[LinkedIn](https://www.linkedin.com/in/archana-goud-7697111ab/)
