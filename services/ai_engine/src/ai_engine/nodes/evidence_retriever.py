"""Placeholder evidence retriever node."""

from ai_engine.interfaces.evidence_retriever import EvidenceRetriever
from ai_engine.state import EngineState


class EvidenceRetrieverNode(EvidenceRetriever):
    async def run(self, state: EngineState) -> EngineState:
        state.evidence_snippets = [
            "Mock evidence from case study A.",
            "Mock evidence from SOP control mapping.",
        ]
        return state
