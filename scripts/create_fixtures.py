
from pathlib import Path

import pymupdf


FIXTURES = Path("data/fixtures")
FIXTURES.mkdir(parents=True, exist_ok=True)

digital_pdf = FIXTURES / "sample_invoice_digital.pdf"
scanned_pdf = FIXTURES / "sample_invoice_scanned.pdf"
scanned_image = FIXTURES / "sample_invoice_scanned.png"

# Create a digitally generated invoice.
document = pymupdf.open()
page = document.new_page(width=595, height=842)

# Header
page.insert_text(
    (50, 65),
    "ACME OFFICE SUPPLIES",
    fontsize=22,
    fontname="helv",
    color=(0.1, 0.2, 0.4),
)

page.insert_text((50, 90), "123 Business Street", fontsize=10)
page.insert_text((50, 105), "New York, NY 10001", fontsize=10)

page.insert_text(
    (400, 65),
    "INVOICE",
    fontsize=20,
    fontname="helv",
)

# Invoice details
details = [
    "Invoice Number: INV-2026-1042",
    "Invoice Date: 2026-11-20",
    "Due Date: 2026-12-20",
    "Purchase Order: PO-4521",
]

y = 160
for line in details:
    page.insert_text((50, y), line, fontsize=11)
    y += 22

# Customer
page.insert_text((50, 275), "BILL TO", fontsize=11, fontname="hebo")
page.insert_text((50, 298), "Example Corporation", fontsize=11)
page.insert_text((50, 315), "456 Customer Avenue", fontsize=10)

# Table header
page.draw_line((50, 365), (545, 365), width=1)
page.insert_text((50, 385), "Description", fontsize=10, fontname="hebo")
page.insert_text((350, 385), "Quantity", fontsize=10, fontname="hebo")
page.insert_text((430, 385), "Unit Price", fontsize=10, fontname="hebo")
page.insert_text((510, 385), "Amount", fontsize=10, fontname="hebo")
page.draw_line((50, 395), (545, 395), width=0.5)

# Line item
page.insert_text((50, 420), "Office supplies", fontsize=10)
page.insert_text((365, 420), "10", fontsize=10)
page.insert_text((430, 420), "85.00", fontsize=10)
page.insert_text((510, 420), "850.00", fontsize=10)

page.draw_line((50, 445), (545, 445), width=0.5)

# Totals
page.insert_text((400, 485), "Subtotal: 850.00", fontsize=11)
page.insert_text((400, 510), "Tax: 68.00", fontsize=11)
page.insert_text((400, 540), "Total: USD 918.00", fontsize=13, fontname="hebo")

page.insert_text(
    (50, 650),
    "Thank you for your business!",
    fontsize=11,
)

document.save(digital_pdf)
document.close()

# Render the digital PDF as an image.
with pymupdf.open(digital_pdf) as document:
    page = document[0]
    pixmap = page.get_pixmap(dpi=300, alpha=False)
    pixmap.save(scanned_image)

# Create a new PDF containing only the rendered image.
# This simulates a scanned document with no embedded text.
image_document = pymupdf.open()
image_page = image_document.new_page(width=595, height=842)
image_page.insert_image(image_page.rect, filename=str(scanned_image))

image_document.save(scanned_pdf)
image_document.close()

print("Created:")
print(digital_pdf)
print(scanned_image)
print(scanned_pdf)
