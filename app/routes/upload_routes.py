from typing import List
from fastapi import APIRouter, UploadFile, File, Form, HTTPException
from app.schemas import UploadDocumentResponse, UploadRfpResponse, SectionItem
from app.services.file_service import save_project_document, parse_and_store_rfp, get_sections_by_document_id
from app.services.project_service import get_project_by_id

upload_router = APIRouter()


@upload_router.post("/projects/upload-document", response_model=UploadDocumentResponse)
def upload_project_document(
    project_id: str = Form(...),
    category: str = Form(...),
    file: UploadFile = File(...),
) -> UploadDocumentResponse:
    """Upload a file into a selected project category."""
    project = get_project_by_id(project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")

    try:
        document_id = save_project_document(project_id, category, file)
    except ValueError as err:
        raise HTTPException(status_code=400, detail=str(err))
    except FileNotFoundError as err:
        raise HTTPException(status_code=404, detail=str(err))

    return UploadDocumentResponse(
        document_id=document_id,
        filename=file.filename,
        category=category,
        project_id=project_id,
        document_type="project_doc",
    )


@upload_router.post("/upload-rfp", response_model=UploadRfpResponse)
def upload_rfp(file: UploadFile = File(...)) -> UploadRfpResponse:
    """Upload an RFP/RFE file, parse it, and store sections."""
    try:
        document_id, filename, sections = parse_and_store_rfp(file)
    except ValueError:
        raise HTTPException(status_code=400, detail="Only PDF and DOCX files are supported")
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))

    section_items: List[SectionItem] = [SectionItem(**section) for section in sections]
    return UploadRfpResponse(document_id=document_id, filename=filename, sections=section_items)


@upload_router.get("/documents/{document_id}/sections", response_model=List[SectionItem])
def get_document_sections(document_id: int) -> List[SectionItem]:
    """Return parsed sections for an uploaded RFP/RFE document."""
    sections = get_sections_by_document_id(document_id)
    if not sections:
        raise HTTPException(status_code=404, detail="Sections not found for this document")
    return [SectionItem(**section) for section in sections]
