"""
Session 4 - Task 2: WhatsApp Chat PDF Text Extractor & 500-Character Chunker
"""

import os
import sys
import PyPDF2

# Ensure UTF-8 output encoding
sys.stdout.reconfigure(encoding='utf-8')

def extract_and_chunk_pdf(pdf_path: str, chunk_char_size: int = 500) -> list[str]:
    """
    Extracts text from a PDF file using PyPDF2 and splits it into fixed 500-character chunks.
    """
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"File not found: {pdf_path}")

    reader = PyPDF2.PdfReader(pdf_path)
    full_text = ""
    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            full_text += page_text + "\n"

    print(f"Total Extracted Character Count: {len(full_text)}")

    # Fixed 500-character slicing
    chunks = []
    for i in range(0, len(full_text), chunk_char_size):
        chunk = full_text[i : i + chunk_char_size]
        chunks.append(chunk)

    return chunks

def main():
    pdf_path = os.path.join(os.path.dirname(__file__), "whatsapp_chat.pdf")
    
    print("=" * 70)
    print("WHATSAPP CHAT 500-CHARACTER CHUNKER")
    print("=" * 70)

    chunks_list = extract_and_chunk_pdf(pdf_path, chunk_char_size=500)

    print(f"\nTotal 500-Character Chunks Created: {len(chunks_list)}")
    print("=" * 70)

    for idx, chunk in enumerate(chunks_list, 1):
        print(f"\n--- CHUNK {idx} (Length: {len(chunk)} characters) ---")
        print(chunk)
        print("-" * 70)

if __name__ == "__main__":
    main()
