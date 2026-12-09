
import pytest
from pydantic import ValidationError

from document_intelligence.models.extraction import (
    ExtractedWord,
    ExtractedDocument,
)


def test_valid_extracted_word():
    word = ExtractedWord(
        text="Invoice",
        page_number=1,
        x0=50,
        y0=40,
        x1=100,
        y1=60,
        confidence=96,
        source="ocr",
    )

    assert word.text == "Invoice"
    assert word.page_number == 1


def test_invalid_page_number():
    with pytest.raises(ValidationError):
        ExtractedWord(
            text="Invoice",
            page_number=0,
            x0=50,
            y0=40,
            x1=100,
            y1=60,
            source="native",
        )


def test_invalid_bounding_box():
    with pytest.raises(ValidationError):
        ExtractedWord(
            text="Invoice",
            page_number=1,
            x0=100,
            y0=40,
            x1=50,
            y1=60,
            source="native",
        )


def test_valid_extracted_document():
    word = ExtractedWord(
        text="Invoice",
        page_number=1,
        x0=50,
        y0=40,
        x1=100,
        y1=60,
        source="native",
    )

    document = ExtractedDocument(
        filename="sample_invoice.pdf",
        page_count=1,
        words=[word],
        extraction_methods=["native"],
    )

    assert document.page_count == 1
    assert len(document.words) == 1
