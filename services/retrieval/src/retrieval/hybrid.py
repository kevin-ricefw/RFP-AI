"""Hybrid retrieval placeholder service."""

from retrieval.bm25 import BM25Retriever
from retrieval.interface import RetrievalService
from retrieval.reranker import Reranker
from retrieval.structured_lookup import StructuredLookup
from retrieval.vector import VectorRetriever


class HybridRetrievalService(RetrievalService):
    def __init__(self) -> None:
        self.bm25 = BM25Retriever()
        self.vector = VectorRetriever()
        self.structured = StructuredLookup()
        self.reranker = Reranker()

    async def retrieve(self, query: str) -> list[str]:
        results = []
        results.extend(await self.bm25.search(query))
        results.extend(await self.vector.search(query))
        results.extend(await self.structured.search(query))
        return await self.reranker.rerank(results)
