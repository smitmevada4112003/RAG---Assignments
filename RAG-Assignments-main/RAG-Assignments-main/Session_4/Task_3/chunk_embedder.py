"""
Session 4 - Task 3: Sentence Transformer Chunk Embedder (paraphrase-MiniLM-L6-v2)
"""

import os
import sys
import PyPDF2
from sentence_transformers import SentenceTransformer

# Ensure UTF-8 output formatting
sys.stdout.reconfigure(encoding='utf-8')

def get_whatsapp_chunks(pdf_path: str, chunk_char_size: int = 500) -> list[str]:
    reader = PyPDF2.PdfReader(pdf_path)
    full_text = ""
    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            full_text += page_text + "\n"

    chunks = [full_text[i : i + chunk_char_size] for i in range(0, len(full_text), chunk_char_size)]
    return chunks

def main():
    pdf_path = os.path.join(os.path.dirname(__file__), "whatsapp_chat.pdf")
    chunks = get_whatsapp_chunks(pdf_path, chunk_char_size=500)

    print("=" * 70)
    print("WHATSAPP CHAT CHUNK EMBEDDER")
    print("=" * 70)
    print(f"Loaded {len(chunks)} text chunks from PDF.")

    # Load paraphrase-MiniLM-L6-v2 model as hinted
    model_name = "paraphrase-MiniLM-L6-v2"
    print(f"Loading embedding model '{model_name}'...")
    model = SentenceTransformer(model_name)

    # Generate embeddings and store in list
    embeddings_list = []
    for idx, chunk in enumerate(chunks, 1):
        embedding = model.encode(chunk)
        embeddings_list.append(embedding)

    print(f"\nSuccessfully generated embeddings for all {len(embeddings_list)} chunks!")
    print(f"Type of embeddings storage: {type(embeddings_list)}")

    print("\nEMBEDDING VECTOR DETAILS:")
    print("-" * 70)
    for idx, emb in enumerate(embeddings_list, 1):
        print(f"Chunk {idx} Embedding Shape: {emb.shape} | Vector Dimension: {len(emb)}")
        print(f" First 5 Vector Values: {emb[:5]}")
        print("-" * 70)

if __name__ == "__main__":
    main()
