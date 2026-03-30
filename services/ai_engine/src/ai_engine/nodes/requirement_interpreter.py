"""Placeholder requirement interpreter node."""

from ai_engine.interfaces.requirement_interpreter import RequirementInterpreter
from ai_engine.state import EngineState


class RequirementInterpreterNode(RequirementInterpreter):
    async def run(self, state: EngineState) -> EngineState:
        state.interpreted_requirement = (
            "Mock interpretation: provide implementation approach, milestones, and evidence."
        )
        return state
