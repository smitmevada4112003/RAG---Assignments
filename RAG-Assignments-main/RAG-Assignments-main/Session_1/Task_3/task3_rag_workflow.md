# Session 1 - Task 3: Basic Workflow Diagram of RAG

## 1. RAG System Workflow Architecture

The diagram below illustrates the end-to-end workflow of a Retrieval-Augmented Generation (RAG) system, showing how external document retrieval seamlessly integrates with a Large Language Model to answer user queries.

---

## 2. Mermaid Workflow Diagram

```mermaid
graph TD
    A[User Query] --> B[Embedding Model]
    B --> C[Query Vector]
    C --> D[Vector Database / Document Index]
    E[External Knowledge Base / PDF / Docs] -->|Chunking & Embedding| D
    D -->|Similarity Search / Top-K Retrieval| F[Retrieved Context Documents]
    A --> G[Prompt Synthesizer / Template]
    F --> G
    G -->|Augmented Prompt| H[Large Language Model - LLM]
    H --> I[Grounded & Accurate Answer]

    subgraph Step 1: Retrieval Phase
    B
    C
    D
    F
    end

    subgraph Step 2: Augmentation Phase
    G
    end

    subgraph Step 3: Generation Phase
    H
    I
    end
```

---

## 3. ASCII Text Diagram Representation

```
+-----------------------------------------------------------------------------------+
|                                 RAG PIPELINE FLOW                                 |
+-----------------------------------------------------------------------------------+

 [ USER QUERY ] : "What is the refund policy for cancelled flights?"
        |
        v
 +-----------------------+       +------------------------------------------------+
 | 1. EMBEDDING MODEL    |       | KNOWLEDGE BASE (Documents / PDFs / FAQs / DB)  |
 | (e.g. MiniLM / OpenAI)|       +------------------------------------------------+
 +-----------------------+                               |
        | (Query Vector)                                 v (Chunk & Embed)
        v                                                |
 +--------------------------------------------------------------------------------+
 | 2. VECTOR DATABASE (FAISS / ChromaDB / Qdrant)                                  |
 |    - Computes Cosine / Dot Product Similarity                                  |
 |    - Retrieves Top-K Relevant Document Chunks                                  |
 +--------------------------------------------------------------------------------+
        |
        v (Retrieved Context Chunks)
 +--------------------------------------------------------------------------------+
 | 3. PROMPT AUGMENTATION                                                         |
 |    System Prompt + User Query + [Retrieved Context Snippets]                   |
 +--------------------------------------------------------------------------------+
        |
        v (Augmented Prompt)
 +--------------------------------------------------------------------------------+
 | 4. LARGE LANGUAGE MODEL (LLM: GPT-4, Llama-3, Gemini)                          |
 |    - Generates factual answer restricted to retrieved context                  |
 +--------------------------------------------------------------------------------+
        |
        v
 [ GENERATED ANSWER ] : "According to Section 4.2 of the Policy, full refunds..."
```

---

## 4. Explanation of Key Workflow Steps

1. **User Query Input**: The end user submits a question in natural language.
2. **Retrieve Documents (Embedding & Vector Search)**:
   * The query is converted into a vector embedding using an embedding model.
   * The vector database calculates vector similarity (e.g., Cosine Similarity) against indexed knowledge chunks.
   * The most relevant top-$k$ text snippets are fetched.
3. **Combine with LLM (Prompt Augmentation)**:
   * The retrieved text snippets are formatted alongside the original user question into an enriched prompt template (e.g., *"Answer the question based strictly on the context below: ..."*).
4. **Generate Answer**:
   * The LLM processes the augmented context and generates a precise, hallucination-free answer grounded in factual external data.
