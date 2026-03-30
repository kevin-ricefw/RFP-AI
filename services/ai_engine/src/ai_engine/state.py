"""Engine state models for orchestration flow."""

from pydantic import BaseModel, Field


class EngineState(BaseModel):
    """Shared mutable state passed between AI engine nodes."""

    rfe_id: str
    section_id: str | None = None
    question: str = ""
    interpreted_requirement: str = ""
    mapped_terms: dict[str, str] = Field(default_factory=dict)
    evidence_snippets: list[str] = Field(default_factory=list)
    draft_response: str = ""
    verification_notes: list[str] = Field(default_factory=list)
