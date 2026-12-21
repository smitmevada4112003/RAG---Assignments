"""
Session 2 - Task 4: Cosine Similarity Analysis of Food Sentences
"""

import numpy as np
from sentence_transformers import SentenceTransformer, util

def main():
    # 1. Load all-MiniLM-L6-v2 model
    model = SentenceTransformer("all-MiniLM-L6-v2")

    # 2. Define the target sentence pair
    sent1 = "The burger was delicious"
    sent2 = "I enjoyed the burger a lot"

    # 3. Compute vector embeddings
    emb1 = model.encode(sent1, convert_to_tensor=True)
    emb2 = model.encode(sent2, convert_to_tensor=True)

    # 4. Compute cosine similarity using PyTorch / Sentence Transformers util
    similarity = util.cos_sim(emb1, emb2).item()

    print("=" * 70)
    print("COSINE SIMILARITY ANALYSIS")
    print("=" * 70)
    print(f"Sentence 1: '{sent1}'")
    print(f"Sentence 2: '{sent2}'")
    print(f"\nCosine Similarity Score: {similarity:.4f} ({similarity * 100:.2f}%)")
    print("=" * 70)
    print("\nINTERPRETATION:")
    print("-" * 70)
    if similarity > 0.70:
        print("RESULT: High Semantic Similarity!")
        print("Reasoning:")
        print("1. Both sentences express positive sentiment regarding the taste and experience of eating a burger.")
        print("2. Words like 'delicious' and 'enjoyed ... a lot' map to nearly identical semantic regions in the vector space.")
        print("3. Although the exact word choice differs ('delicious' vs 'enjoyed a lot'), the embedding model effectively captures the underlying meaning.")
    else:
        print("RESULT: Low/Moderate Similarity")

if __name__ == "__main__":
    main()
