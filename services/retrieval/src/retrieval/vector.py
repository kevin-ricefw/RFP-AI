"""Vector retrieval placeholder."""


class VectorRetriever:
    async def search(self, query: str) -> list[str]:
        return [f"Vector mock result for: {query}"]
