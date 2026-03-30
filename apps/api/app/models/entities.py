"""Database entities for core RFE workflow."""

from datetime import datetime
from uuid import uuid4

from sqlalchemy import DateTime, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


def _uuid() -> str:
    return str(uuid4())


class RFEDocument(Base):
    """Uploaded RFE document record."""

    __tablename__ = "rfe_documents"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=_uuid)
    file_name: Mapped[str] = mapped_column(String(255), nullable=False)
    storage_path: Mapped[str] = mapped_column(String(500), nullable=False)
    status: Mapped[str] = mapped_column(String(50), default="uploaded")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    sections: Mapped[list["RFESection"]] = relationship(back_populates="document")


class RFESection(Base):
    """Parsed section extracted from an RFE document."""

    __tablename__ = "rfe_sections"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=_uuid)
    rfe_document_id: Mapped[str] = mapped_column(ForeignKey("rfe_documents.id"), nullable=False)
    section_key: Mapped[str] = mapped_column(String(50), nullable=False)
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    body: Mapped[str] = mapped_column(Text, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    document: Mapped[RFEDocument] = relationship(back_populates="sections")


class UserQuerySession(Base):
    """User question and context tracking for a given RFE."""

    __tablename__ = "user_query_sessions"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=_uuid)
    rfe_document_id: Mapped[str] = mapped_column(ForeignKey("rfe_documents.id"), nullable=False)
    question: Mapped[str] = mapped_column(Text, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


class GeneratedResponse(Base):
    """Generated draft response per user question."""

    __tablename__ = "generated_responses"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=_uuid)
    query_session_id: Mapped[str] = mapped_column(ForeignKey("user_query_sessions.id"), nullable=False)
    section_id: Mapped[str] = mapped_column(ForeignKey("rfe_sections.id"), nullable=False)
    content: Mapped[str] = mapped_column(Text, nullable=False)
    status: Mapped[str] = mapped_column(String(50), default="draft")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


class Citation(Base):
    """Evidence citation attached to a generated response."""

    __tablename__ = "citations"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=_uuid)
    response_id: Mapped[str] = mapped_column(ForeignKey("generated_responses.id"), nullable=False)
    source_label: Mapped[str] = mapped_column(String(255), nullable=False)
    excerpt: Mapped[str] = mapped_column(Text, nullable=False)
    locator: Mapped[str] = mapped_column(String(255), nullable=False)
    confidence: Mapped[str] = mapped_column(String(20), default="medium")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
