"""
Session 3 - Task 1: Basic FAISS Vector Index Creation
"""

import faiss
import numpy as np

def main():
    print("=" * 70)
    print("FAISS SONG EMBEDDINGS INDEX CREATION")
    print("=" * 70)

    # 1. Set parameters: 5 songs, 4-dimensional embeddings
    num_songs = 5
    dimension = 4
    np.random.seed(42)  # For reproducible random vectors

    # 2. Generate 5 random 4D vectors (float32 datatype required by FAISS)
    song_embeddings = np.random.random((num_songs, dimension)).astype("float32")
    song_names = [
        "Song A (Bohemian Rhapsody)",
        "Song B (Hotel California)",
        "Song C (Shape of You)",
        "Song D (Blinding Lights)",
        "Song E (Kesariya)"
    ]

    print("Generated 5 Song Embeddings (4D):")
    for name, emb in zip(song_names, song_embeddings):
        print(f" - {name}: {emb}")

    # 3. Create FAISS Flat L2 Index
    index = faiss.IndexFlatL2(dimension)
    print(f"\nInitial Index Is Trained: {index.is_trained}")

    # 4. Add vectors to index
    index.add(song_embeddings)

    # 5. Print total index size (number of vectors stored)
    print(f"\nFAISS Index Created Successfully!")
    print(f"Total Vectors Stored in FAISS Index (Index Size): {index.ntotal}")
    print("=" * 70)

if __name__ == "__main__":
    main()
