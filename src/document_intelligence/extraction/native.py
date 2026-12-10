
from pathlib import Path

import pymupdf

from document_intelligence.models.extraction import (
    ExtractedDocument,
    ExtractedWord,
)


def extract_native_page(
    page: pymupdf.Page,
    page_number: int,
) -> list[ExtractedWord]:

    extracted_words = []

    words = page.get_text("words")

    for word in words:
        x0, y0, x1, y1, text, *_ = word

        if not text.strip():
            continue

        extracted_words.append(
            ExtractedWord(
                text=text,
                page_number=page_number,
                x0=x0,
                y0=y0,
                x1=x1,
                y1=y1,
                confidence=None,
                source="native",
            )
        )

    return extracted_words


def extract_native(pdf_path: Path) -> ExtractedDocument:
    extracted_words = []

    with pymupdf.open(pdf_path) as document:
        page_count = len(document)

        for page_number, page in enumerate(document, start=1):
            extracted_words.extend(
                extract_native_page(page, page_number)
            )

    return ExtractedDocument(
        filename=pdf_path.name,
        page_count=page_count,
        words=extracted_words,
        extraction_methods=["native"],
    )
