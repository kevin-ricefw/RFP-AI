"""RFE domain API schemas."""

from datetime import datetime

from pydantic import BaseModel, Field


class RFEUploadRequest(BaseModel):
    """Upload metadata request (non-file fallback)."""

    file_name: str = Field(..., examples=["rfe_123.pdf"])


class RFEUploadResponse(BaseModel):
    """Upload response payload."""

    rfe_id: str
    file_name: str
    status: str
    uploaded_at: datetime


class SectionMetadata(BaseModel):
    """RFE section summary."""

    section_id: str
    section_key: str
    title: str
    status: str


class SectionDetailResponse(BaseModel):
    """Full RFE section response."""

    section_id: str
    section_key: str
    title: str
    body: str
    status: str


class AskQuestionRequest(BaseModel):
    """Ask-question request payload."""

    question: str
    section_id: str | None = None


class CitationItem(BaseModel):
    """Citation response item."""

    citation_id: str
    source_label: str
    excerpt: str
    locator: str
    confidence: str


class AskQuestionResponse(BaseModel):
    """Ask-question response payload."""

    response_id: str
    answer: str
    citations: list[CitationItem]


class GapAnalysisRequest(BaseModel):
    """Gap analysis request payload."""

    scope: str = Field(default="full_rfe")


class GapItem(BaseModel):
    """Gap analysis item."""

    section_id: str
    gap_type: str
    severity: str
    description: str


class GapAnalysisResponse(BaseModel):
    """Gap analysis response payload."""

    rfe_id: str
    summary: str
    gaps: list[GapItem]


class CitationListResponse(BaseModel):
    """Citations list for response."""

    response_id: str
    citations: list[CitationItem]
