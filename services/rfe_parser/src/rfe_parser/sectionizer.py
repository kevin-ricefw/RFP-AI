"""Sectionizer placeholder for chunking parsed content."""

from rfe_parser.models import ParsedSection


class Sectionizer:
    async def sectionize(self, raw_text: str) -> list[ParsedSection]:
        return [
            ParsedSection(
                section_id="sec_raw_1",
                section_key="0.1",
                title="Sectionized Placeholder",
                body=raw_text[:300],
            )
        ]
