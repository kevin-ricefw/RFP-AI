"""DOCX parser placeholder."""

from rfe_parser.interfaces import DocumentParser
from rfe_parser.models import ParsedDocument, ParsedSection


class DOCXParser(DocumentParser):
    async def parse(self, file_path: str) -> ParsedDocument:
        return ParsedDocument(
            document_id="doc_docx_001",
            file_name=file_path,
            sections=[
                ParsedSection(
                    section_id="sec_docx_1",
                    section_key="1.0",
                    title="DOCX Placeholder Section",
                    body="TODO: integrate real DOCX extraction.",
                )
            ],
        )
