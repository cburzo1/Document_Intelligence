
from pathlib import Path

import pymupdf

from document_intelligence.models.extraction import (
    ExtractedDocument,
    ExtractedWord,
)
from document_intelligence.extraction.native import extract_native_page
from document_intelligence.extraction.ocr import extract_ocr_page


def extract_document(
    pdf_path: Path,
    min_native_text_length: int = 20,
    dpi: int = 300,
    psm: int = 3,
) -> ExtractedDocument:

    if min_native_text_length < 1:
        raise ValueError("min_native_text_length must be at least 1")

    extracted_words: list[ExtractedWord] = []
    methods_used: list[str] = []

    with pymupdf.open(pdf_path) as document:
        page_count = len(document)

        if page_count == 0:
            raise ValueError("PDF contains no pages")

        for page_number, page in enumerate(document, start=1):

            # Step 1: Determine whether the page contains native text.
            native_text = page.get_text("text")
            usable_text = "".join(native_text.split())

            # Step 2: Choose the appropriate extraction engine.
            if len(usable_text) >= min_native_text_length:

                page_words = extract_native_page(
                    page,
                    page_number,
                )
                method = "native"

            else:

                page_words = extract_ocr_page(
                    page,
                    page_number,
                    dpi=dpi,
                    psm=psm,
                )
                method = "ocr"

            # Step 3: Aggregate the results.
            extracted_words.extend(page_words)

            if method not in methods_used:
                methods_used.append(method)

    return ExtractedDocument(
        filename=pdf_path.name,
        page_count=page_count,
        words=extracted_words,
        extraction_methods=methods_used,
    )
