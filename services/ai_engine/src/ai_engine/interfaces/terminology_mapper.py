from abc import ABC, abstractmethod

from ai_engine.state import EngineState


class TerminologyMapper(ABC):
    @abstractmethod
    async def run(self, state: EngineState) -> EngineState:
        pass
