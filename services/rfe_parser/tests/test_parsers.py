from rfe_parser.docx_parser import DOCXParser
from rfe_parser.pdf_parser import PDFParser


async def test_pdf_parser_stub() -> None:
    parsed = await PDFParser().parse("sample.pdf")
    assert parsed.sections


async def test_docx_parser_stub() -> None:
    parsed = await DOCXParser().parse("sample.docx")
    assert parsed.sections
