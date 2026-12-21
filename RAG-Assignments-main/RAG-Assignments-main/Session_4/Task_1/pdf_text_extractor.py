"""
Session 4 - Task 1: PDF Text Extraction using PyPDF2
"""

import os
import sys
import PyPDF2

# Ensure UTF-8 output formatting
sys.stdout.reconfigure(encoding='utf-8')

def extract_pdf_text(pdf_path: str) -> str:
    """
    Extracts all text from a PDF file using PyPDF2 library.
    """
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"PDF file not found at path: {pdf_path}")

    reader = PyPDF2.PdfReader(pdf_path)
    extracted_text = []

    print(f"Reading PDF: {os.path.basename(pdf_path)}")
    print(f"Total Pages Found: {len(reader.pages)}")
    print("=" * 70)

    for idx, page in enumerate(reader.pages, 1):
        page_text = page.extract_text()
        extracted_text.append(page_text)

    full_text = "\n".join(extracted_text)
    return full_text

def main():
    pdf_file = os.path.join(os.path.dirname(__file__), "sample_resume.pdf")
    
    print("=" * 70)
    print("PyPDF2 TEXT EXTRACTION DEMO")
    print("=" * 70)
    
    extracted_content = extract_pdf_text(pdf_file)

    print("\n--- EXTRACTED TEXT CONTENT ---\n")
    print(extracted_content)
    print("=" * 70)

if __name__ == "__main__":
    main()
