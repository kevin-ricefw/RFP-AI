"""Placeholder terminology mapper node."""

from ai_engine.interfaces.terminology_mapper import TerminologyMapper
from ai_engine.state import EngineState


class TerminologyMapperNode(TerminologyMapper):
    async def run(self, state: EngineState) -> EngineState:
        state.mapped_terms = {"turnaround": "delivery_window", "security posture": "control_framework"}
        return state
