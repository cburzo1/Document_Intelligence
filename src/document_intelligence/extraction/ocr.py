
from pathlib import Path

import pymupdf
import pytesseract
from pytesseract import Output
from PIL import Image

from document_intelligence.models.extraction import (
    ExtractedDocument,
    ExtractedWord,
)


def extract_ocr_page(
    page: pymupdf.Page,
    page_number: int,
    dpi: int = 300,
    psm: int = 3,
) -> list[ExtractedWord]:

    extracted_words = []

    pixmap = page.get_pixmap(dpi=dpi, alpha=False)

    image = Image.frombytes(
        "RGB",
        [pixmap.width, pixmap.height],
        pixmap.samples,
    )

    results = pytesseract.image_to_data(
        image,
        lang="eng",
        config=f"--psm {psm}",
        output_type=Output.DICT,
    )

    for i, text in enumerate(results["text"]):
        text = text.strip()

        if not text:
            continue

        confidence = float(results["conf"][i])

        if confidence < 0:
            continue

        #convert Pixels to pdf points: coordinate normalization
        scale = dpi / 72

        x0 = results["left"][i] / scale
        y0 = results["top"][i] / scale
        x1 = (results["left"][i] + results["width"][i]) / scale
        y1 = (results["top"][i] + results["height"][i]) / scale

        extracted_words.append(
            ExtractedWord(
                text=text,
                page_number=page_number,
                x0=x0,
                y0=y0,
                x1=x1,
                y1=y1,
                confidence=confidence,
                source="ocr",
            )
        )

    return extracted_words


def extract_ocr(
    pdf_path: Path,
    dpi: int = 300,
    psm: int = 3,
) -> ExtractedDocument:

    extracted_words = []

    with pymupdf.open(pdf_path) as document:
        page_count = len(document)

        for page_number, page in enumerate(document, start=1):
            extracted_words.extend(
                extract_ocr_page(
                    page,
                    page_number,
                    dpi=dpi,
                    psm=psm,
                )
            )

    return ExtractedDocument(
        filename=pdf_path.name,
        page_count=page_count,
        words=extracted_words,
        extraction_methods=["ocr"],
    )
