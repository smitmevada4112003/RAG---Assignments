"""
Session 3 - Task 2: ChromaDB Restaurant Vector Database Retrieval
"""

import chromadb
import numpy as np

def main():
    print("=" * 70)
    print("CHROMADB RESTAURANT VECTOR RETRIEVAL")
    print("=" * 70)

    # 1. Initialize an in-memory ChromaDB client
    client = chromadb.Client()

    # Create or get collection
    collection = client.get_or_create_collection(name="restaurant_collection")

    # 2. Define 5 restaurants and generate random 3D vector embeddings
    np.random.seed(101)
    restaurants = [
        "Barbeque Nation",
        "Domino's Pizza",
        "Punjab Grill",
        "Subway",
        "Mainland China"
    ]
    
    # 5 random 3D vectors
    embeddings = np.random.uniform(low=0.0, high=1.0, size=(5, 3)).tolist()
    ids = [f"rest_{i+1}" for i in range(5)]

    print("Inserting 5 Restaurants with 3D Vector Embeddings into ChromaDB:")
    for r_id, r_name, emb in zip(ids, restaurants, embeddings):
        print(f" ID: {r_id} | Name: {r_name} | Vector: {emb}")

    # 3. Add items to ChromaDB collection
    collection.add(
        documents=restaurants,
        embeddings=embeddings,
        ids=ids
    )

    # 4. Define a sample 3D query vector
    query_vector = [0.5, 0.2, 0.8]
    print(f"\nTarget Search Query Vector: {query_vector}")

    # 5. Query top 1 most similar restaurant
    results = collection.query(
        query_embeddings=[query_vector],
        n_results=1
    )

    most_similar_name = results['documents'][0][0]
    matched_id = results['ids'][0][0]
    distance = results['distances'][0][0]

    print("\n" + "=" * 70)
    print("RETRIEVAL RESULT:")
    print("=" * 70)
    print(f"Most Similar Restaurant: {most_similar_name}")
    print(f"ChromaDB Record ID    : {matched_id}")
    print(f"Distance Score        : {distance:.4f}")
    print("=" * 70)

if __name__ == "__main__":
    main()
