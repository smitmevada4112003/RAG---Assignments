"""
Session 3 - Task 3: Movie Search using FAISS Vector Index
"""

import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

def search_top_movies(query: str, movie_titles: list[str], movie_descriptions: list[str], top_k: int = 2):
    """
    Encodes query and movie descriptions using SentenceTransformers,
    indexes them in FAISS, and returns top_k most similar movie titles.
    """
    # 1. Load embedding model
    model = SentenceTransformer("all-MiniLM-L6-v2")

    # 2. Compute embeddings for movie descriptions
    desc_embeddings = model.encode(movie_descriptions, convert_to_numpy=True).astype("float32")

    # 3. Normalize vectors for Cosine Similarity (IndexFlatIP)
    faiss.normalize_L2(desc_embeddings)
    dimension = desc_embeddings.shape[1]

    # 4. Initialize FAISS index
    index = faiss.IndexFlatIP(dimension)
    index.add(desc_embeddings)

    # 5. Embed and normalize query vector
    query_vector = model.encode([query], convert_to_numpy=True).astype("float32")
    faiss.normalize_L2(query_vector)

    # 6. Perform top_k similarity search
    distances, indices = index.search(query_vector, top_k)

    print("=" * 70)
    print(f"SEARCH QUERY: '{query}'")
    print("=" * 70)
    print(f"Top {top_k} Most Similar Movie Results:")
    print("-" * 70)

    results = []
    for rank in range(top_k):
        idx = indices[0][rank]
        score = distances[0][rank]
        title = movie_titles[idx]
        desc = movie_descriptions[idx]
        results.append((title, score, desc))
        print(f"Rank {rank + 1}: {title}")
        print(f" Similarity Score: {score:.4f}")
        print(f" Description: {desc}")
        print("-" * 70)

    return results

def main():
    movies = [
        ("The Dark Knight", "A vigilante hero fights high-octane explosive explosive action, crime, and chaos in Gotham City."),
        ("Mad Max: Fury Road", "In a post-apocalyptic wasteland, survivors engage in relentless high-speed vehicular combat and action battles."),
        ("The Notebook", "A heartwarming romantic drama chronicling the enduring love story between two young lovers."),
        ("Superbad", "Two high school friends go on a hilarious comedy adventure trying to buy alcohol for a party."),
        ("Interstellar", "A team of astronauts travels through a wormhole in space to ensure humanity's survival.")
    ]

    titles = [m[0] for m in movies]
    descriptions = [m[1] for m in movies]

    search_query = "action movie"
    search_top_movies(search_query, titles, descriptions, top_k=2)

if __name__ == "__main__":
    main()
