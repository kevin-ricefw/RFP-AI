"""Parsed section output models."""

from pydantic import BaseModel


class ParsedSection(BaseModel):
    section_id: str
    section_key: str
    title: str
    body: str


class ParsedDocument(BaseModel):
    document_id: str
    file_name: str
    sections: list[ParsedSection]
