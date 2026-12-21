# Task Flow API
This is RESTful API for Task Flow application. It is written in Python using FastAPI web framework.

## Tech stack
| Component              | Technology                      |
| :--------------------- | :------------------------------ |
| Programming language   | Python 3.15+                    |
| Web framework          | FastAPI                         |
| ORM                    | SQLAlchemy 2.0                  |
| Database migrations    | Alembic                         |
| Data validation        | Pydantic v2                     |
| Database               | PostgreSQL 19                   |
| Authorization          | JWT, access and refresh tokens  |
| Password hashing       | Argon2                          |
| Tests                  | Pytest                          |
| Containerization       | Docker, Docker Compose          |
| API documentation      | OpenAPI / Swagger UI            |
| Environment management | uv                              |
| Settings loading       | Pydantic-settings               |

## Running checks, tests and formats
All commands are run from root directory starting with `uv run`.

To run `ruff`, `ty` checks and `pytest` tests, execute:
```bash
uv run bash scripts/check.sh
```
To lint and format the code, run:
```bash
uv run bash scripts/format.sh
```
