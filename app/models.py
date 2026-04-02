from pydantic import BaseModel
from typing import Optional, List


class ProjectModel(BaseModel):
    id: int
    project_id: str
    project_name: str
    created_at: str
    metadata_path: str


class UploadedDocumentModel(BaseModel):
    id: int
    project_id: Optional[str]
    category: Optional[str]
    filename: str
    file_path: str
    document_type: str
    uploaded_at: str


class ExtractedSectionModel(BaseModel):
    id: int
    document_id: int
    section_title: str
    section_text: str


class RfeRequestModel(BaseModel):
    id: int
    rfe_id: str
    client_name: str
    rfe_name: str
    rfe_date: str
    created_at: str


class RfeDocumentModel(BaseModel):
    id: int
    rfe_id: str
    filename: str
    s3_address: str
    file_path: str
    uploaded_at: str


class CommunicationHistoryModel(BaseModel):
    id: int
    rfe_id: str
    question: str
    answer: str
    created_at: str


class CitationModel(BaseModel):
    source: str
    text: str
