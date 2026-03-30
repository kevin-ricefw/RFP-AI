"""Placeholder verifier node."""

from ai_engine.interfaces.verifier import Verifier
from ai_engine.state import EngineState


class VerifierNode(Verifier):
    async def run(self, state: EngineState) -> EngineState:
        state.verification_notes.append("Mock verifier: draft is coherent and source-backed.")
        return state
