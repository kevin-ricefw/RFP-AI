"""Parser interfaces."""

from abc import ABC, abstractmethod

from rfe_parser.models import ParsedDocument


class DocumentParser(ABC):
    @abstractmethod
    async def parse(self, file_path: str) -> ParsedDocument:
        pass
