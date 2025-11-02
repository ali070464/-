#!/usr/bin/env python3
"""
تقرأ JSON الناتج عن detect_changed_pages.py ثم تشغّل عملية OCR + شرح لكل صفحة مُحدّدة فقط.
"""
import json
import sys
from scripts.process_pdf import process_single_page

def load_changed(path):
    with open(path, 'r', encoding='utf-8') as f:
        return json.load(f)

def main():
    if len(sys.argv) < 2:
        print("Usage: run_for_changed.py changed_pages.json")
        sys.exit(1)
    data = load_changed(sys.argv[1])
    for file_entry in data.get("files", []):
        pdf_path = file_entry["path"]
        pages = file_entry.get("pages", [])
        if not pages:
            continue
        for p in pages:
            try:
                process_single_page(pdf_path, p, output_root="explanations")
            except Exception as e:
                print(f"Error processing {pdf_path} page {p}: {e}")

if __name__ == "__main__":
    main()