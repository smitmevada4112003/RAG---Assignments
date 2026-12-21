"""
Session 2 - Task 3: Sentence Embeddings using sentence-transformers (all-MiniLM-L6-v2)
"""

from sentence_transformers import SentenceTransformer

def main():
    # 1. Load the pre-trained all-MiniLM-L6-v2 sentence transformer model
    model_name = "all-MiniLM-L6-v2"
    print(f"Loading embedding model '{model_name}'...")
    model = SentenceTransformer(model_name)

    # 2. Define three sample food review sentences
    sentences = [
        "The pizza was amazing",
        "Service was slow",
        "Loved the ambience"
    ]

    print("\nGenerating embedding vectors for food reviews:")
    print("=" * 70)

    # 3. Generate embeddings
    embeddings = model.encode(sentences)

    for i, (sentence, embedding) in enumerate(zip(sentences, embeddings), 1):
        print(f"\nSentence {i}: '{sentence}'")
        print(f"Embedding Vector Dimension: {len(embedding)}")
        print(f"First 10 Values of Vector: {embedding[:10]}")
        print(f"Full Vector Data Type: {type(embedding)}, Shape: {embedding.shape}")
        print("-" * 70)

if __name__ == "__main__":
    main()
