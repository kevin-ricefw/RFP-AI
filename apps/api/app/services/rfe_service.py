"""Application service for RFE flows."""

from app.repositories.rfe_repository import RFERepository
from app.schemas.rfe import (
    AskQuestionRequest,
    AskQuestionResponse,
    CitationItem,
    GapAnalysisRequest,
    GapAnalysisResponse,
    GapItem,
    RFEUploadResponse,
    SectionDetailResponse,
    SectionMetadata,
)


class RFEService:
    """Encapsulate RFE business logic and orchestration."""

    def __init__(self, repository: RFERepository) -> None:
        self.repository = repository

    async def upload_rfe(self, file_name: str) -> RFEUploadResponse:
        """Handle upload workflow using repository placeholder."""

        record = await self.repository.create_upload_record(file_name=file_name)
        return RFEUploadResponse(**record)

    async def get_sections(self, rfe_id: str) -> list[SectionMetadata]:
        """List section metadata for an RFE."""

        return await self.repository.list_sections(rfe_id)

    async def get_section_detail(self, rfe_id: str, section_id: str) -> SectionDetailResponse:
        """Fetch section detail."""

        return await self.repository.get_section(rfe_id, section_id)

    async def ask_question(self, rfe_id: str, request: AskQuestionRequest) -> AskQuestionResponse:
        """Return a mock response for a section-wise question."""

        # TODO: wire AI engine orchestrator when implemented.
        citations = [
            CitationItem(
                citation_id="cit_ask_001",
                source_label="Sample Statement of Work",
                excerpt="Implementation includes phased onboarding and QA controls.",
                locator="sow.pdf#p=4",
                confidence="medium",
            )
        ]
        return AskQuestionResponse(
            response_id="resp_mock_001",
            answer=(
                f"Stub answer for RFE {rfe_id}. "
                f"Question received: '{request.question}'. TODO: replace with AI reasoning pipeline."
            ),
            citations=citations,
        )

    async def gap_analysis(self, rfe_id: str, request: GapAnalysisRequest) -> GapAnalysisResponse:
        """Return a mock gap analysis for UI development."""

        gaps = [
            GapItem(
                section_id="sec_2",
                gap_type="missing_evidence",
                severity="medium",
                description="Technical requirement lacks mapped evidence snippet.",
            )
        ]
        return GapAnalysisResponse(
            rfe_id=rfe_id,
            summary=f"Stub gap analysis for scope '{request.scope}'.",
            gaps=gaps,
        )
