# RFE / RFP Response Copilot

A simple local skeleton app for managing projects, uploading documents, parsing RFP/RFE files, and asking mock questions.

## Project structure

- `app/` - FastAPI backend code and web frontend templates
  - `app/templates/` - HTML templates for the web app
- `data/` - local file storage
  - `projects/` - project folders and documents
  - `uploads/` - uploaded RFP/RFE files
- `requirements.txt` - Python dependencies

## Install dependencies

1. Create and activate a Python environment.

```bash
python -m venv .venv
.venv\Scripts\activate
```

2. Install packages.

```bash
pip install -r requirements.txt
```

## Run the app

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Open the browser at `http://localhost:8000` or go directly to:

- `http://localhost:8000/projects` for project management
- `http://localhost:8000/response` for RFE upload and mock response generation

## How it works

- Create a project in the UI
- Upload project documents into categories
- Upload an RFP/RFE file (PDF or DOCX)
- The backend extracts simple sections and saves them in SQLite
- Ask a question and receive a mock response with dummy citations

## Notes for future development

- Real AI logic should be added in `app/services/qa_service.py`
- Improved document retrieval can be added later
- ChromaDB is a future placeholder and is not required for the current skeleton
