"""
Session 2 - Task 1: Word-Based Text Chunker Implementation
"""

import os

def chunk_text(text: str, chunk_size: int, overlap: int) -> list[str]:
    """
    Splits a given text string into chunks of `chunk_size` words with `overlap` words.
    
    Args:
        text (str): The input text to be chunked.
        chunk_size (int): Number of words per chunk.
        overlap (int): Number of overlapping words between consecutive chunks.
        
    Returns:
        list[str]: A list of text chunks.
    """
    if chunk_size <= 0:
        raise ValueError("chunk_size must be greater than 0")
    if overlap >= chunk_size:
        raise ValueError("overlap must be strictly less than chunk_size")

    words = text.strip().split()
    if not words:
        return []

    chunks = []
    step = chunk_size - overlap
    
    for i in range(0, len(words), step):
        chunk_words = words[i : i + chunk_size]
        chunk_str = " ".join(chunk_words)
        chunks.append(chunk_str)
        # Stop if the current chunk reached the end of the text
        if i + chunk_size >= len(words):
            break
            
    return chunks


if __name__ == "__main__":
    file_path = os.path.join(os.path.dirname(__file__), "wikipedia_sample.txt")
    with open(file_path, "r", encoding="utf-8") as f:
        sample_text = f.read()

    total_words = len(sample_text.split())
    print(f"Loaded Wikipedia Sample Text | Total Words: {total_words}")
    print("=" * 70)

    # Test chunk_text with chunk_size=100 and overlap=20
    chunk_size = 100
    overlap = 20
    chunks = chunk_text(sample_text, chunk_size=chunk_size, overlap=overlap)

    print(f"Generated {len(chunks)} chunks (Chunk Size={chunk_size}, Overlap={overlap}):\n")
    for idx, chunk in enumerate(chunks, 1):
        word_count = len(chunk.split())
        print(f"--- CHUNK {idx} ({word_count} words) ---")
        print(chunk[:150] + "..." if len(chunk) > 150 else chunk)
        print("-" * 70)
