# Next.js Frontend for RFP Response Copilot

This directory contains a standalone Next.js frontend that can be used with the existing FastAPI backend.

## Setup

1. Open a terminal in `ui/nextjs`
2. Install dependencies:

```bash
npm install
```

3. Run the frontend:

```bash
npm run dev
```

4. Make sure the backend is running on `http://localhost:8000`

## Notes

- The frontend proxies API calls through `app/api/proxy/[...path]/route.ts`
- This avoids browser CORS issues when the backend and frontend run on different ports
- The frontend uses existing backend endpoints such as:
  - `GET /api/projects`
  - `POST /api/projects/create`
  - `POST /api/projects/upload-document`
  - `POST /api/upload-rfp`
  - `POST /api/ask`

## Run with a different backend host

Set `BACKEND_URL` in the environment before running Next.js:

```bash
set BACKEND_URL=http://localhost:8000
npm run dev
```
