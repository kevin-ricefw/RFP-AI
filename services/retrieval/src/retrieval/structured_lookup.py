"""Structured lookup placeholder."""


class StructuredLookup:
    async def search(self, query: str) -> list[str]:
        return [f"Structured lookup mock for: {query}"]
