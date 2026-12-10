
from pathlib import Path

from document_intelligence.extraction.native import extract_native


FIXTURE_PATH = (
    Path(__file__).resolve().parents[1]
    / "data"
    / "fixtures"
    / "sample_invoice_digital.pdf"
)


def test_native_extraction_returns_document():
    document = extract_native(FIXTURE_PATH)

    assert document.filename == "sample_invoice_digital.pdf"
    assert document.page_count == 1
    assert document.extraction_methods == ["native"]
    assert len(document.words) > 0


def test_native_extraction_returns_expected_words():
    document = extract_native(FIXTURE_PATH)

    extracted_text = [word.text for word in document.words]

    assert "ACME" in extracted_text
    assert "INV-2026-1042" in extracted_text
    assert "918.00" in extracted_text


def test_native_extraction_preserves_word_metadata():
    document = extract_native(FIXTURE_PATH)

    invoice_number = next(
        word for word in document.words
        if word.text == "INV-2026-1042"
    )

    assert invoice_number.page_number == 1
    assert invoice_number.source == "native"
    assert invoice_number.confidence is None
    assert invoice_number.x1 > invoice_number.x0
    assert invoice_number.y1 > invoice_number.y0

def test_native_coordinates_are_in_bounds():
    result = extract_native(FIXTURE_PATH)

    for word in result.words:
        assert 0 <= word.x0 <= 595
        assert 0 <= word.x1 <= 595
        assert 0 <= word.y0 <= 842
        assert 0 <= word.y1 <= 842