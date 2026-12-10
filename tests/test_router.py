
from pathlib import Path

from document_intelligence.extraction.router import extract_document

#more convenient to do this here because we want to call multiple
#files for testing inside the tests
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


def test_router_handles_mixed_pdf():

    pdf_path = FIXTURES / "sample_invoice_mixed.pdf"

    result = extract_document(pdf_path)

    # Both pages should be represented.
    assert result.page_count == 2

    # Both extraction methods should have been used.
    assert result.extraction_methods == ["native", "ocr"]

    # Separate the extracted words by page.
    page_1_words = [
        word for word in result.words
        if word.page_number == 1
    ]

    page_2_words = [
        word for word in result.words
        if word.page_number == 2
    ]

    # Confirm each page used the correct engine.
    assert len(page_1_words) > 0
    assert len(page_2_words) > 0

    assert all(word.source == "native" for word in page_1_words)
    assert all(word.source == "ocr" for word in page_2_words)

    # Confirm expected invoice content was extracted.
    page_1_text = [word.text for word in page_1_words]
    page_2_text = [word.text for word in page_2_words]

    assert "INV-2026-1042" in page_1_text
    assert "ACME" in page_2_text
