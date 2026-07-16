import pytesseract
from PIL import Image
from pdf2image import convert_from_path
import os

# Tesseract path
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# Poppler path
POPPLER_PATH = r"D:\poppler\poppler-26.02.0\Library\bin"


def extract_text(filepath):

    ext = os.path.splitext(filepath)[1].lower()

    if ext == ".pdf":

        images = convert_from_path(
            filepath,
            poppler_path=POPPLER_PATH
        )

        text = ""

        for image in images:
            text += pytesseract.image_to_string(image)

        return text

    else:

        image = Image.open(filepath)

        return pytesseract.image_to_string(image)