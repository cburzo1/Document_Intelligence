
from pathlib import Path

import pymupdf
import pytesseract
from pytesseract import Output
from PIL import Image

from document_intelligence.models.extraction import (
    ExtractedDocument,
    ExtractedWord,
)


def extract_ocr(
    pdf_path: Path,
    dpi: int = 300,
    psm: int = 3,
) -> ExtractedDocument:

    extracted_words = []

    with pymupdf.open(pdf_path) as document:
        page_count = len(document)

        for page_number, page in enumerate(document, start=1):

            # Render the PDF page into an image.
            pixmap = page.get_pixmap(dpi=dpi, alpha=False)

            # Convert the rendered image into a Pillow image.
            image = Image.frombytes(
                "RGB",
                [pixmap.width, pixmap.height],
                pixmap.samples,
            )

            # Run Tesseract and retrieve word-level information.
            results = pytesseract.image_to_data(
                image,
                lang="eng",
                config=f"--psm {psm}",
                output_type=Output.DICT,
            )

            # Convert Tesseract's output into our data model.
            for i, text in enumerate(results["text"]):
                text = text.strip()

                if not text:
                    continue

                confidence = float(results["conf"][i])

                # Tesseract uses -1 for entries without a word confidence.
                if confidence < 0:
                    continue

                x0 = results["left"][i]
                y0 = results["top"][i]
                x1 = x0 + results["width"][i]
                y1 = y0 + results["height"][i]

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

    return ExtractedDocument(
        filename=pdf_path.name,
        page_count=page_count,
        words=extracted_words,
        extraction_methods=["ocr"],
    )
