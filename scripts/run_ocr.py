
from pathlib import Path

import pytesseract
from PIL import Image
from pytesseract import Output


image_path = Path("data/fixtures/sample_invoice_scanned.png")
image = Image.open(image_path)

results = pytesseract.image_to_data(
    image,
    lang="eng",
    config="--psm 11",
    output_type=Output.DICT,
)

for i, word in enumerate(results["text"]):
    word = word.strip()

    if word:
        print(
            f"Word: {word:<20} "
            f"X: {results['left'][i]:<5} "
            f"Y: {results['top'][i]:<5} "
            f"Width: {results['width'][i]:<5} "
            f"Height: {results['height'][i]:<5} "
            f"Confidence: {results['conf'][i]}"
        )


'''from pathlib import Path

import pytesseract
from PIL import Image


image_path = Path("data/fixtures/sample_invoice_scanned.png")
image = Image.open(image_path)

print("Image dimensions:", image.size)

for mode in [3, 6, 11]:
    print(f"\n--- OCR RESULTS: PSM {mode} ---")

    config = f"--psm {mode}"

    recognized_text = pytesseract.image_to_string(
        image,
        lang="eng",
        config=config,
    )

    print(recognized_text)'''


'''from pathlib import Path

import pytesseract
from PIL import Image


image_path = Path("data/fixtures/sample_invoice_scanned.png")

image = Image.open(image_path)

recognized_text = pytesseract.image_to_string(
    image,
    lang="eng",
)

print("--- OCR RESULTS ---")
print(recognized_text)'''
