# Architecture Overview

## Monorepo Layout
- `apps/frontend`: Next.js App Router UI skeleton.
- `apps/api`: FastAPI backend with stub routes and SQLAlchemy models.
- `services/*`: AI engine, parser, retrieval, verifier, and ingestion placeholders.
- `packages/*`: shared schemas, prompts, glossary, and utilities.

## Current State
- Fully runnable UI + API skeleton with mock responses.
- No real OCR, embedding, LLM, or production retrieval implementation yet.
- Contracts and module seams are ready for incremental implementation.
