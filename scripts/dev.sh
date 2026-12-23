#!/usr/bin/env bash
set -e

docker compose up -d
alembic upgrade head

uvicorn app.main:app --reload

docker compose down
