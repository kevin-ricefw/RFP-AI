"""RFE API route definitions."""

from fastapi import APIRouter, Depends, File, UploadFile

from app.dependencies.services import get_rfe_service
from app.schemas.rfe import (
    AskQuestionRequest,
    AskQuestionResponse,
    GapAnalysisRequest,
    GapAnalysisResponse,
    RFEUploadResponse,
    SectionDetailResponse,
    SectionMetadata,
)
from app.services.rfe_service import RFEService

router = APIRouter(prefix="/rfe", tags=["rfe"])


@router.post("/upload", response_model=RFEUploadResponse)
async def upload_rfe(
    file: UploadFile = File(...),
    service: RFEService = Depends(get_rfe_service),
) -> RFEUploadResponse:
    """Upload an RFE document and return stored metadata."""

    return await service.upload_rfe(file.filename)


@router.get("/{rfe_id}/sections", response_model=list[SectionMetadata])
async def list_sections(
    rfe_id: str,
    service: RFEService = Depends(get_rfe_service),
) -> list[SectionMetadata]:
    """List section metadata for the selected RFE."""

    return await service.get_sections(rfe_id)


@router.get("/{rfe_id}/sections/{section_id}", response_model=SectionDetailResponse)
async def get_section(
    rfe_id: str,
    section_id: str,
    service: RFEService = Depends(get_rfe_service),
) -> SectionDetailResponse:
    """Retrieve one parsed section with body content."""

    return await service.get_section_detail(rfe_id, section_id)


@router.post("/{rfe_id}/ask", response_model=AskQuestionResponse)
async def ask_section_question(
    rfe_id: str,
    payload: AskQuestionRequest,
    service: RFEService = Depends(get_rfe_service),
) -> AskQuestionResponse:
    """Ask a question against the selected RFE/section context."""

    return await service.ask_question(rfe_id, payload)


@router.post("/{rfe_id}/gap-analysis", response_model=GapAnalysisResponse)
async def run_gap_analysis(
    rfe_id: str,
    payload: GapAnalysisRequest,
    service: RFEService = Depends(get_rfe_service),
) -> GapAnalysisResponse:
    """Run gap analysis to highlight missing evidence and risks."""

    return await service.gap_analysis(rfe_id, payload)
