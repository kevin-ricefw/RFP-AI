from typing import List
from fastapi import APIRouter, HTTPException, UploadFile, File, Form
from app.schemas import RfeCreateRequest, RfeResponse, RfeDocumentResponse, CommunicationHistoryItem
from app.services.rfe_service import (
    get_all_rfes,
    get_rfe_by_id,
    create_rfe,
    delete_rfe,
    get_rfe_documents,
    add_rfe_document,
    delete_rfe_document,
    get_communication_history,
)

rfe_router = APIRouter()


@rfe_router.get("/rfes", response_model=List[RfeResponse])
def list_rfes() -> List[RfeResponse]:
    """Return the list of saved RFEs."""
    rfes = get_all_rfes()
    return [RfeResponse(**rfe) for rfe in rfes]


@rfe_router.get("/rfes/{rfe_id}", response_model=RfeResponse)
def get_rfe_route(rfe_id: str) -> RfeResponse:
    """Return a specific RFE by ID."""
    rfe = get_rfe_by_id(rfe_id)
    if not rfe:
        raise HTTPException(status_code=404, detail="RFE not found")
    return RfeResponse(**rfe)


@rfe_router.post("/rfes/create", response_model=RfeResponse)
def create_rfe_route(request: RfeCreateRequest) -> RfeResponse:
    """Create a new RFE."""
    try:
        rfe = create_rfe(request.client_name, request.rfe_name, request.rfe_date)
        return RfeResponse(**rfe)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@rfe_router.delete("/rfes/{rfe_id}")
def delete_rfe_route(rfe_id: str) -> dict:
    """Delete an RFE and its associated documents and history."""
    success = delete_rfe(rfe_id)
    if not success:
        raise HTTPException(status_code=404, detail="RFE not found")
    return {"message": f"RFE '{rfe_id}' deleted"}


@rfe_router.get("/rfes/{rfe_id}/documents", response_model=List[RfeDocumentResponse])
def get_rfe_documents_route(rfe_id: str) -> List[RfeDocumentResponse]:
    """Return uploaded documents for a selected RFE."""
    rfe = get_rfe_by_id(rfe_id)
    if not rfe:
        raise HTTPException(status_code=404, detail="RFE not found")
    docs = get_rfe_documents(rfe_id)
    return [RfeDocumentResponse(**doc) for doc in docs]


@rfe_router.post("/rfes/{rfe_id}/upload-document", response_model=RfeDocumentResponse)
def upload_rfe_document(rfe_id: str, file: UploadFile = File(...)) -> RfeDocumentResponse:
    """Upload a document to an RFE."""
    try:
        doc = add_rfe_document(rfe_id, file)
        return RfeDocumentResponse(**doc)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@rfe_router.delete("/rfes/documents/{document_id}")
def delete_rfe_document_route(document_id: int) -> dict:
    """Delete a specific RFE document."""
    success = delete_rfe_document(document_id)
    if not success:
        raise HTTPException(status_code=404, detail="Document not found")
    return {"message": "Document deleted"}


@rfe_router.get("/rfes/{rfe_id}/communication", response_model=List[CommunicationHistoryItem])
def get_communication_history_route(rfe_id: str) -> List[CommunicationHistoryItem]:
    """Return communication history for an RFE."""
    rfe = get_rfe_by_id(rfe_id)
    if not rfe:
        raise HTTPException(status_code=404, detail="RFE not found")
    history = get_communication_history(rfe_id)
    return [CommunicationHistoryItem(**item) for item in history]