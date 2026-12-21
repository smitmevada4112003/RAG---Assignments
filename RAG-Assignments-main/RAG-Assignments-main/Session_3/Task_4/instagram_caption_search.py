"""
Session 3 - Task 4: Instagram Caption Search in ChromaDB
"""

import sys
import os
import chromadb
import numpy as np

# Ensure UTF-8 standard output for Windows console environment
sys.stdout.reconfigure(encoding='utf-8')

def main():
    print("=" * 70)
    print("INSTAGRAM CAPTION SIMILARITY SEARCH IN CHROMADB")
    print("=" * 70)

    # 1. Initialize ChromaDB client & collection
    client = chromadb.Client()
    collection = client.get_or_create_collection(name="instagram_captions")

    # 2. Sample Instagram captions (ASCII-safe text)
    captions = [
        "Saturday night chill & peaceful weekend vibes",
        "Sunday brunch with the best crew #WeekendMood",
        "Unwinding after a long week #WeekendVibes",
        "Hard work pays off! Late night coding session",
        "Monday morning rush! Back to the hustle"
    ]

    # 3. Generate 4D vectors for embeddings
    np.random.seed(42)
    embeddings = [
        [0.85, 0.90, 0.10, 0.05],  # Weekend vibes 1
        [0.80, 0.88, 0.12, 0.08],  # Weekend vibes 2
        [0.88, 0.92, 0.05, 0.02],  # Weekend vibes 3
        [0.10, 0.15, 0.90, 0.85],  # Work caption
        [0.05, 0.10, 0.85, 0.95]   # Monday caption
    ]

    ids = [f"cap_{i+1}" for i in range(len(captions))]

    collection.add(
        documents=captions,
        embeddings=embeddings,
        ids=ids
    )

    # 4. Search query vector for 'Weekend vibes'
    query_text = "Weekend vibes"
    query_vector = [0.86, 0.91, 0.08, 0.04]  # High alignment with weekend vectors

    # 5. Query top 3 most similar captions
    results = collection.query(
        query_embeddings=[query_vector],
        n_results=3
    )

    print(f"\nUser Search Query: '{query_text}'")
    print("Top 3 Retrived Instagram Captions:\n")
    print("-" * 70)

    for rank in range(3):
        cap_id = results['ids'][0][rank]
        cap_doc = results['documents'][0][rank]
        dist = results['distances'][0][rank]
        print(f"Rank {rank + 1} | ID: {cap_id} | Distance: {dist:.4f}")
        print(f" Caption: \"{cap_doc}\"")
        print("-" * 70)

    print("\nONE-LINE EXPLANATION OF RETRIEVAL:")
    print("ChromaDB retrieves captions by calculating vector distance (Euclidean/Cosine) between the query embedding and stored caption embeddings, selecting the top-k nearest vector neighbors.")
    print("=" * 70)

if __name__ == "__main__":
    main()
