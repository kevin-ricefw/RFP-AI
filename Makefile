.PHONY: install install-api install-frontend run-api run-frontend lint format test up down

install: install-api install-frontend

install-api:
	cd apps/api && pip install -e .[dev]

install-frontend:
	cd apps/frontend && npm install

run-api:
	cd apps/api && uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

run-frontend:
	cd apps/frontend && npm run dev

lint:
	cd apps/api && ruff check . && mypy .
	cd apps/frontend && npm run lint

format:
	cd apps/api && ruff format .
	cd apps/frontend && npm run format

test:
	cd apps/api && pytest
	cd apps/frontend && npm run test

up:
	docker compose up --build

down:
	docker compose down
