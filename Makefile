# Recipes only call programs directly (no shell syntax), so they run in
# Git Bash, PowerShell and Linux alike.

.PHONY: test lint train-quick up down requirements check-commit thesis-check thesis-build

test:
	uv run pytest

lint:
	uv run ruff check .
	uv run ruff format --check .

train-quick:
	uv run python -m lp.training.run --mode quick

# docker-compose.yml follows in phase 12
up:
	docker compose up --build -d

down:
	docker compose down

requirements:
	uv export --quiet --format requirements-txt --no-dev --no-emit-project --no-hashes --output-file requirements.txt

check-commit:
	uv run python scripts/check_commit.py

thesis-check:
	uv run python thesis/tools/thesis.py check

thesis-build:
	uv run python thesis/tools/thesis.py build
