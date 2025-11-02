#!/usr/bin/env python3
"""
تشغيل OCR على صورة وإرجاع نص.
يعتمد على pytesseract.
"""
import pytesseract
from PIL import Image

def ocr_image_to_text(image_path, lang='ara+eng'):
    img = Image.open(image_path)
    text = pytesseract.image_to_string(img, lang=lang)
    return text