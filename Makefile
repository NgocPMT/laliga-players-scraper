.PHONY: lint lint-fix format format-check typecheck check dev

lint:
	uv run ruff check .

lint-fix:
	uv run ruff check --fix .

format:
	uv run ruff format .

format-check:
	uv run ruff format --check .

typecheck:
	uv run ty check .

check: lint format-check typecheck

dev:
	uv run fastapi dev