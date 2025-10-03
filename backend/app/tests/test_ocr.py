import pytest
from app.services.ocr.engine import ocr_engine
from fastapi import UploadFile
from io import BytesIO

def test_ocr_simple_text():
    # Simulate an uploaded file
    content = b"Glucose: 120\nHbA1c: 5.5"
    file = UploadFile(filename="test.txt", file=BytesIO(content))
    text = ocr_engine(file)
    assert "Glucose" in text
    assert "HbA1c" in text
