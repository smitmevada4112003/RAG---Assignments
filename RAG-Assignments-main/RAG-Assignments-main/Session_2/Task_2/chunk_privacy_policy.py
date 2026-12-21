"""
Session 2 - Task 2: Privacy Policy Chunking Script (100 words, 20 overlap)
"""

import os
import sys

# Import chunk_text from Session 2 Task 1
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "Task_1")))
# pyrefly: ignore [missing-import]
from chunker import chunk_text

def main():
    policy_path = os.path.join(os.path.dirname(__file__), "privacy_policy.txt")
    with open(policy_path, "r", encoding="utf-8") as f:
        policy_text = f.read()

    total_words = len(policy_text.split())
    print(f"Privacy Policy Loaded | Total Words: {total_words}")
    print("=" * 80)

    # Chunk into 100-word chunks with 20-word overlap
    chunks = chunk_text(policy_text, chunk_size=100, overlap=20)
    print(f"Total Chunks Generated: {len(chunks)}")
    print("=" * 80)
    print("PRINTING THE FIRST 3 CHUNKS:\n")

    for idx, chunk in enumerate(chunks[:3], 1):
        words = chunk.split()
        print(f"=== CHUNK {idx} (Word Count: {len(words)}) ===")
        print(chunk)
        print("-" * 80)

if __name__ == "__main__":
    main()
