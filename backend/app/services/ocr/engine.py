import pytesseract
from PIL import Image
from pdf2image import convert_from_path
from app.services.ocr.preprocess import preprocess_image
from typing import Union
import tempfile

def ocr_from_image(image: Image.Image) -> str:
    """
    Preprocess and extract text from a single PIL image.
    """
    preprocessed = preprocess_image(image)
    text = pytesseract.image_to_string(preprocessed, lang="eng")
    return text

def ocr_from_pdf(pdf_file: Union[str, bytes]) -> str:
    """
    Convert PDF to images, run OCR on each page.
    """
    if isinstance(pdf_file, bytes):
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
            tmp.write(pdf_file)
            tmp_path = tmp.name
    else:
        tmp_path = pdf_file

    pages = convert_from_path(tmp_path)
    full_text = ""
    for page in pages:
        full_text += ocr_from_image(page) + "\n"

    return full_text

def ocr_engine(file) -> str:
    """
    Detect type (PDF or image) and extract text.
    """
    filename = file.filename.lower()
    content = file.file.read()

    if filename.endswith(".pdf"):
        text = ocr_from_pdf(content)
    else:
        img = Image.open(file.file)
        text = ocr_from_image(img)

    return text
