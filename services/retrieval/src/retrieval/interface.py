"""Retrieval service interface."""

from abc import ABC, abstractmethod


class RetrievalService(ABC):
    @abstractmethod
    async def retrieve(self, query: str) -> list[str]:
        pass
