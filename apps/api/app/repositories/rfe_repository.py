"""Repository placeholder for RFE data access."""

from datetime import UTC, datetime

from app.schemas.rfe import SectionDetailResponse, SectionMetadata


class RFERepository:
    """Mock repository with static data for scaffold behavior."""

    async def create_upload_record(self, file_name: str) -> dict[str, str | datetime]:
        """Persist an uploaded file record (stub)."""

        return {
            "rfe_id": "rfe_mock_001",
            "file_name": file_name,
            "status": "uploaded",
            "uploaded_at": datetime.now(UTC),
        }

    async def list_sections(self, rfe_id: str) -> list[SectionMetadata]:
        """Return parsed sections for an RFE (stub)."""

        return [
            SectionMetadata(
                section_id="sec_1",
                section_key="1.1",
                title="Project Overview",
                status="parsed",
            ),
            SectionMetadata(
                section_id="sec_2",
                section_key="2.3",
                title="Technical Requirements",
                status="parsed",
            ),
        ]

    async def get_section(self, rfe_id: str, section_id: str) -> SectionDetailResponse:
        """Return one section detail (stub)."""

        return SectionDetailResponse(
            section_id=section_id,
            section_key="2.3",
            title="Technical Requirements",
            body="Placeholder section text. TODO: connect parser output.",
            status="ready",
        )
