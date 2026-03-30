"""Cross-service request and response models."""

from pydantic import BaseModel


class RFEUpload(BaseModel):
    rfe_id: str
    file_name: str
    status: str


class SectionMetadata(BaseModel):
    section_id: str
    section_key: str
    title: str
    status: str


class Citation(BaseModel):
    citation_id: str
    source_label: str
    excerpt: str
    locator: str
    confidence: str


class AskResponse(BaseModel):
    response_id: str
    answer: str
    citations: list[Citation]


class GapAnalysisItem(BaseModel):
    section_id: str
    gap_type: str
    severity: str
    description: str


class GapAnalysisResponse(BaseModel):
    rfe_id: str
    summary: str
    gaps: list[GapAnalysisItem]


class EngineStateModel(BaseModel):
    rfe_id: str
    section_id: str | None = None
    question: str
    draft_response: str = ""
