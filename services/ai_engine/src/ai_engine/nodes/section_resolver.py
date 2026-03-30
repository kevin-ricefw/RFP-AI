"""Placeholder section resolver node."""

from ai_engine.interfaces.section_resolver import SectionResolver
from ai_engine.state import EngineState


class SectionResolverNode(SectionResolver):
    async def run(self, state: EngineState) -> EngineState:
        state.section_id = state.section_id or "sec_2"
        return state
