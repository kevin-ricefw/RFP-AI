# API App

FastAPI service scaffold for RFE Section Assistant.

## Run
`uvicorn app.main:app --reload --host 0.0.0.0 --port 8000`

## Key Endpoints
- `GET /health`
- `POST /api/v1/rfe/upload`
- `GET /api/v1/rfe/{rfe_id}/sections`
- `GET /api/v1/rfe/{rfe_id}/sections/{section_id}`
- `POST /api/v1/rfe/{rfe_id}/ask`
- `POST /api/v1/rfe/{rfe_id}/gap-analysis`
- `GET /api/v1/responses/{response_id}/citations`
