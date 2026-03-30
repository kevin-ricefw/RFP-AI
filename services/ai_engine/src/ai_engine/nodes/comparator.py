"""Placeholder comparator node."""

from ai_engine.interfaces.comparator import Comparator
from ai_engine.state import EngineState


class ComparatorNode(Comparator):
    async def run(self, state: EngineState) -> EngineState:
        state.verification_notes.append("Mock comparator: no critical mismatch detected.")
        return state
