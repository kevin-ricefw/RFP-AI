from typing import List, Optional
from pydantic import BaseModel


class ProjectCreateRequest(BaseModel):
    project_name: str


class ProjectResponse(BaseModel):
    id: int
    project_id: str
    project_name: str
    created_at: str
    metadata_path: str


class UploadDocumentResponse(BaseModel):
    document_id: int
    filename: str
    category: Optional[str]
    project_id: Optional[str]
    document_type: str


class SectionItem(BaseModel):
    section_title: str
    section_text: str


class RfeCreateRequest(BaseModel):
    client_name: str
    rfe_name: str
    rfe_date: str


class RfeResponse(BaseModel):
    id: int
    rfe_id: str
    client_name: str
    rfe_name: str
    rfe_date: str
    created_at: str


class RfeDocumentResponse(BaseModel):
    id: int
    rfe_id: str
    filename: str
    s3_address: str
    uploaded_at: str


class CommunicationCreateRequest(BaseModel):
    rfe_id: str
    question: str
    answer: str


class CommunicationHistoryItem(BaseModel):
    id: int
    rfe_id: str
    question: str
    answer: str
    created_at: str


class UploadRfpResponse(BaseModel):
    document_id: int
    filename: str
    sections: List[SectionItem]


class AskRequest(BaseModel):
    project_id: Optional[str] = None
    rfe_id: Optional[str] = None
    question: str


class CitationItem(BaseModel):
    source: str
    text: str
    source: str
    text: str


class AskResponse(BaseModel):
    question: str
    project_id: Optional[str] = None
    draft_response: str
    support_status: str
    citations: List[CitationItem]
    gaps: List[str]
    confidence: str
