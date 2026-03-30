"""Repository placeholder for responses and citations."""

from app.schemas.rfe import CitationItem


class ResponseRepository:
    """Mock response repository for skeleton behavior."""

    async def list_citations(self, response_id: str) -> list[CitationItem]:
        """Return citations for a generated response (stub)."""

        return [
            CitationItem(
                citation_id="cit_001",
                source_label="Company Capability Deck",
                excerpt="Team has delivered 20+ similar implementations.",
                locator="capability_deck.pdf#p=12",
                confidence="high",
            ),
            CitationItem(
                citation_id="cit_002",
                source_label="Past Performance Statement",
                excerpt="Average delivery time reduced by 18%.",
                locator="past_performance.docx#section=results",
                confidence="medium",
            ),
        ]
