"""Common API schema objects."""

from pydantic import BaseModel, Field


class HealthResponse(BaseModel):
    """Health check payload."""

    status: str = Field(default="ok")
    service: str = Field(default="rfe-section-assistant-api")
