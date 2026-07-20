.PHONY: dev test lint docker format run

dev:
	uv run -m app.server

run:
	uv run -m app.server

test:
	uv run pytest

lint:
	uv run ruff check .
	uv run mypy app

format:
	uv run black .
	uv run ruff check --fix .

docker:
	docker build -t simple-mcp-server:latest -f Dockerfile .
	docker build -t simple-mcp-server:dev -f Dockerfile.dev .
