"""PDF parser placeholder."""

from rfe_parser.interfaces import DocumentParser
from rfe_parser.models import ParsedDocument, ParsedSection


class PDFParser(DocumentParser):
    async def parse(self, file_path: str) -> ParsedDocument:
        return ParsedDocument(
            document_id="doc_pdf_001",
            file_name=file_path,
            sections=[
                ParsedSection(
                    section_id="sec_pdf_1",
                    section_key="1.0",
                    title="PDF Placeholder Section",
                    body="TODO: integrate real PDF extraction.",
                )
            ],
        )
