
from pathlib import Path

import pymupdf


FIXTURES = Path("data/fixtures")

digital_pdf = FIXTURES / "sample_invoice_digital.pdf"
scanned_pdf = FIXTURES / "sample_invoice_scanned.pdf"
mixed_pdf = FIXTURES / "sample_invoice_mixed.pdf"

mixed_document = pymupdf.open()

# Insert the digital invoice as page 1.
with pymupdf.open(digital_pdf) as digital_document:
    mixed_document.insert_pdf(digital_document)

# Insert the scanned invoice as page 2.
with pymupdf.open(scanned_pdf) as scanned_document:
    mixed_document.insert_pdf(scanned_document)

mixed_document.save(mixed_pdf)
mixed_document.close()

print(f"Created mixed fixture: {mixed_pdf}")
