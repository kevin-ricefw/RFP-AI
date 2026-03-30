# RFE Section Assistant

Production-ready scaffold for an RFE workflow platform with a Next.js frontend, FastAPI backend, and modular AI/retrieval/parser service placeholders.

## What This Includes
- Monorepo structure with `apps`, `services`, `packages`, `data`, `tests`, and `infra`.
- FastAPI API skeleton with all requested stub routes.
- Next.js App Router frontend skeleton with workspace pages/components.
- Shared schema package for cross-service contracts.
- AI engine placeholder orchestration and node interfaces/dummy nodes.
- Parser and retrieval placeholder services.
- SQLAlchemy models + Alembic setup with initial placeholder migration.
- Docker, docker-compose, Makefile, CI workflow, lint/format config.

## Quick Start (Local)
1. Copy env file:
   - `cp .env.example .env` (PowerShell: `Copy-Item .env.example .env`)
2. API setup:
   - `cd apps/api`
   - `pip install -e .[dev]`
   - `uvicorn app.main:app --reload --host 0.0.0.0 --port 8000`
3. Frontend setup (new terminal):
   - `cd apps/frontend`
   - `npm install`
   - `npm run dev`
4. Open:
   - Frontend: `http://localhost:3000`
   - API docs: `http://localhost:8000/docs`

## Docker
From the parent directory that contains this folder:
- `docker compose -f rfe-section-assistant/docker-compose.yml up --build`

## API Routes (Stubbed)
- `GET /health`
- `POST /api/v1/rfe/upload`
- `GET /api/v1/rfe/{rfe_id}/sections`
- `GET /api/v1/rfe/{rfe_id}/sections/{section_id}`
- `POST /api/v1/rfe/{rfe_id}/ask`
- `POST /api/v1/rfe/{rfe_id}/gap-analysis`
- `GET /api/v1/responses/{response_id}/citations`

## TODO For Real Engine Implementation
- Implement OCR/document extraction and robust sectionization.
- Replace mock repositories with PostgreSQL persistence.
- Implement hybrid retrieval (BM25 + vector + reranking) against real stores.
- Implement AI engine node logic and prompt execution.
- Add auth, role controls, audit logs, and production observability.
- Add complete tests (unit/integration/e2e) and evaluation harnesses.
