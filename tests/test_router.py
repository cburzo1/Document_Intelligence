
from pathlib import Path

from document_intelligence.extraction.router import extract_document


FIXTURES = Path("data/fixtures")


def test_router_uses_native_extraction_for_digital_pdf():

    pdf_path = FIXTURES / "sample_invoice_digital.pdf"

    result = extract_document(pdf_path)

    assert result.filename == pdf_path.name
    assert result.page_count == 1
    assert result.extraction_methods == ["native"]

    assert len(result.words) > 0
    assert all(word.source == "native" for word in result.words)

    extracted_text = [word.text for word in result.words]

    assert "ACME" in extracted_text
    assert "INV-2026-1042" in extracted_text


def test_router_uses_ocr_for_scanned_pdf():

    pdf_path = FIXTURES / "sample_invoice_scanned.pdf"

    result = extract_document(pdf_path)

    assert result.filename == pdf_path.name
    assert result.page_count == 1
    assert result.extraction_methods == ["ocr"]

    assert len(result.words) > 0
    assert all(word.source == "ocr" for word in result.words)

    extracted_text = [word.text for word in result.words]

    assert "ACME" in extracted_text
