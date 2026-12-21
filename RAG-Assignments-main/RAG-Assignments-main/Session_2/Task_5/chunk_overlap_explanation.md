# Session 2 - Task 5: Importance of Chunk Overlap in Document Retrieval

## 1. Why Chunk Overlap is Important

When preparing documents for Retrieval-Augmented Generation (RAG), text is split into smaller blocks called **chunks**. If documents are cut cleanly at strict boundaries without overlap, crucial contextual information and relationships spanning across boundary sentences get severed.

### Key Benefits of Chunk Overlap
1. **Preserves Context Across Boundaries**: Ensures key entities, qualifiers, and dependent clauses split across two chunks remain connected in at least one chunk.
2. **Prevents Fragmented Semantic Vectors**: An embedding generated from half a sentence often loses its true meaning, causing vector search retrieval to miss relevant chunks.
3. **Improves LLM Answer Synthesis**: Provides complete context windows so the LLM does not generate incomplete or misleading answers.

---

## 2. Example Scenario: Zomato Restaurant Review Search Failure

### The Setup
Imagine a Zomato user searching for:
> **User Search Query**: *"Find me a restaurant that has great butter chicken but terrible service."*

Suppose a review for a popular restaurant reads:
> *"The butter chicken here is absolutely divine and authentic, but unfortunately the service was painfully slow and the waitstaff were extremely rude."*

---

### Case A: Hard Chunking (Zero Overlap, 15-word Chunks)

* **Chunk 1**: `"The butter chicken here is absolutely divine and authentic, but unfortunately the"`
* **Chunk 2**: `"service was painfully slow and the waitstaff were extremely rude."`

#### What Happens During Vector Search?
* **Chunk 1 Embedding**: Contains positive food review semantics ("butter chicken", "divine", "authentic"). The negative sentiment qualifier ("terrible service") is severed and lost.
* **Chunk 2 Embedding**: Contains negative service complaints ("service slow", "rude waitstaff"), but loses the reference to "butter chicken".
* **Resulting Failure**: If the user specifically searches for *"great butter chicken with terrible service"*, neither chunk matches the complete intent cleanly. Chunk 1 appears purely positive, while Chunk 2 appears to be a generic service complaint without dish attribution. The system might incorrectly recommend or filter out the restaurant!

---

### Case B: Sliding Window Chunking (With 10-word Overlap)

* **Chunk 1**: `"The butter chicken here is absolutely divine and authentic, but unfortunately the service was painfully slow"`
* **Chunk 2**: `"divine and authentic, but unfortunately the service was painfully slow and the waitstaff were extremely rude."`

#### Why Overlap Solves the Problem
Both Chunk 1 and Chunk 2 now preserve the critical link between the dish (**"butter chicken"**) and the service rating (**"painfully slow / rude"**). The vector embedding captures both semantic concepts together, allowing the RAG system to correctly retrieve the review for the user's nuanced query.
