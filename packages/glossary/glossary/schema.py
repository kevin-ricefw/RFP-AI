"""Glossary record schema."""

from pydantic import BaseModel


class GlossaryRecord(BaseModel):
    term: str
    normalized_term: str
    preferred_phrase: str
    notes: str | None = None
