"""Reranker placeholder."""


class Reranker:
    async def rerank(self, results: list[str]) -> list[str]:
        return sorted(results)
