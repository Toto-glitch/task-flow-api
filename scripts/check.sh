#!/usr/bin/env bash
set -e

docker compose up -d
alembic upgrade head

ruff check
ty check
python -m pytest -v

docker compose down
