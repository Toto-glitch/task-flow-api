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

## Local deployment
Firstly, clone the repository. Then install the dependencies:
```bash
uv sync
```
Copy environment variables to .env file and fill them with your values:
```bash
cp .env.example .env
```
To prepare database, run db container and apply alembic migrations:
```bash
docker compose up -d --wait
uv run alembic upgrade head
```
Finally use `uvicorn` to run the development server:
```bash
uv run uvicorn app.main:app
```
The API is available at `http://127.0.0.1:8000`.

The automatic interactive docs will be at `http://127.0.0.1:8000/docs`.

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
