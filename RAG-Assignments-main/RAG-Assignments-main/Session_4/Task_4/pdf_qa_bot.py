"""
Session 4 - Task 4: WhatsApp PDF QA Bot using Cosine Similarity Search
"""

import os
import sys
import PyPDF2
from sentence_transformers import SentenceTransformer, util

# Ensure UTF-8 output formatting
sys.stdout.reconfigure(encoding='utf-8')

def extract_chunks_from_pdf(pdf_path: str, chunk_char_size: int = 500) -> list[str]:
    reader = PyPDF2.PdfReader(pdf_path)
    full_text = ""
    for page in reader.pages:
        txt = page.extract_text()
        if txt:
            full_text += txt + "\n"
            
    chunks = [full_text[i : i + chunk_char_size] for i in range(0, len(full_text), chunk_char_size)]
    return chunks

def find_most_relevant_chunk(question: str, chunks: list[str], model: SentenceTransformer) -> tuple[str, float, int]:
    """
    Computes cosine similarity between user question embedding and chunk embeddings.
    Constraint: Returns the single chunk with the highest similarity score.
    """
    # 1. Embed question and chunks
    question_embedding = model.encode(question, convert_to_tensor=True)
    chunk_embeddings = model.encode(chunks, convert_to_tensor=True)

    # 2. Compute Cosine Similarity tensor
    cosine_scores = util.cos_sim(question_embedding, chunk_embeddings)[0]

    # 3. Find index with max similarity score
    best_idx = int(cosine_scores.argmax().item())
    highest_score = float(cosine_scores[best_idx].item())
    best_chunk = chunks[best_idx]

    return best_chunk, highest_score, best_idx + 1

def main():
    pdf_path = os.path.join(os.path.dirname(__file__), "whatsapp_chat.pdf")
    chunks = extract_chunks_from_pdf(pdf_path, chunk_char_size=500)

    print("=" * 70)
    print("WHATSAPP PDF QA BOT - COSINE SIMILARITY RETRIEVAL")
    print("=" * 70)
    print(f"Loaded {len(chunks)} chunks from '{os.path.basename(pdf_path)}'.")

    print("Loading SentenceTransformer model ('paraphrase-MiniLM-L6-v2')...")
    model = SentenceTransformer("paraphrase-MiniLM-L6-v2")

    # Sample Question as per problem statement
    user_question = "Who messaged the most?"
    
    print(f"\nUSER QUESTION: \"{user_question}\"")
    print("=" * 70)

    best_chunk, score, chunk_num = find_most_relevant_chunk(user_question, chunks, model)

    print(f"RETRIEVAL RESULT (Constraint: Highest Similarity Score):")
    print("-" * 70)
    print(f"Best Matched Chunk : Chunk #{chunk_num}")
    print(f"Cosine Similarity  : {score:.4f} ({score * 100:.2f}%)")
    print(f"\nExtracted Relevant Chunk Content:\n")
    print(best_chunk)
    print("=" * 70)

if __name__ == "__main__":
    main()
