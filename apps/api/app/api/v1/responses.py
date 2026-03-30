"""Response artifact API routes."""

from fastapi import APIRouter, Depends

from app.dependencies.services import get_response_service
from app.schemas.rfe import CitationListResponse
from app.services.response_service import ResponseService

router = APIRouter(prefix="/responses", tags=["responses"])


@router.get("/{response_id}/citations", response_model=CitationListResponse)
async def list_response_citations(
    response_id: str,
    service: ResponseService = Depends(get_response_service),
) -> CitationListResponse:
    """Return citations attached to a generated response."""

    return await service.get_citations(response_id)
