from pathlib import Path
import pymupdf

def inspect_pdf(pdf_path: Path) -> None:
    print(f"\nInspecting: {pdf_path.name}")

    with pymupdf.open(pdf_path) as document:
        for page_number, page in enumerate(document, start=1):
            print(f"\n--- Page {page_number} ---")

            words = page.get_text("words")

            for word in words:
                x0, y0, x1, y1, text, block, line, word_number = word

                print(
                    f"Word: {text:<20} "
                    f"X: {x0:<8.1f} "
                    f"Y: {y0:<8.1f} "
                    f"Width: {x1 - x0:<8.1f} "
                    f"Height: {y1 - y0:<8.1f} "
                    f"Block: {block:<4} "
                    f"Line: {line:<4}"
                )

if __name__ == "__main__":
    fixtures = Path("data/fixtures")
    inspect_pdf(fixtures / "sample_invoice_digital.pdf")

'''from pathlib import Path

import pymupdf


def inspect_pdf(pdf_path: Path) -> None:
    print(f"\nInspecting: {pdf_path.name}")

    with pymupdf.open(pdf_path) as document:
        print(f"Number of pages: {len(document)}")

        for page_number, page in enumerate(document, start=1):
            text = page.get_text("text")

            print(f"\n--- Page {page_number} ---")
            print(text)

            print(f"Extracted characters: {len(text)}")


if __name__ == "__main__":
    fixtures = Path("data/fixtures")

    inspect_pdf(fixtures / "sample_invoice_digital.pdf")
    inspect_pdf(fixtures / "sample_invoice_scanned.pdf")'''
