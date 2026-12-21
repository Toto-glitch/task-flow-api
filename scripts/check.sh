#!/usr/bin/env bash

ruff check app
ty check app
python -m pytest -v
