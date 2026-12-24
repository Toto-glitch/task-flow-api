#!/usr/bin/env bash
set -e

ruff check
ty check
python -m pytest -v
