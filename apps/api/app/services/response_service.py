"""Application service for response and citation operations."""

from app.repositories.response_repository import ResponseRepository
from app.schemas.rfe import CitationListResponse


class ResponseService:
    """Service for retrieval of generated response assets."""

    def __init__(self, repository: ResponseRepository) -> None:
        self.repository = repository

    async def get_citations(self, response_id: str) -> CitationListResponse:
        """Fetch citation list for a response id."""

        citations = await self.repository.list_citations(response_id)
        return CitationListResponse(response_id=response_id, citations=citations)
