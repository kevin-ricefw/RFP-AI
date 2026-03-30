"""Placeholder response composer node."""

from ai_engine.interfaces.response_composer import ResponseComposer
from ai_engine.state import EngineState


class ResponseComposerNode(ResponseComposer):
    async def run(self, state: EngineState) -> EngineState:
        state.draft_response = (
            "Mock draft response. TODO: replace with grounded generation and citation formatting."
        )
        return state
