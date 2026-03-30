"""Placeholder evidence reranker node."""

from ai_engine.interfaces.evidence_reranker import EvidenceReranker
from ai_engine.state import EngineState


class EvidenceRerankerNode(EvidenceReranker):
    async def run(self, state: EngineState) -> EngineState:
        state.evidence_snippets = sorted(state.evidence_snippets)
        return state
