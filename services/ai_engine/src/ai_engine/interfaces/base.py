"""Abstract interfaces for AI engine node contracts."""

from abc import ABC, abstractmethod

from ai_engine.state import EngineState


class EngineNode(ABC):
    """Common node interface for pipeline components."""

    @abstractmethod
    async def run(self, state: EngineState) -> EngineState:
        """Execute node logic and return updated state."""
