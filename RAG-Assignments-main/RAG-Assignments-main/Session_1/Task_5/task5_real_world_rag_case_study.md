# Session 1 - Task 5: Real-World Enterprise RAG Case Study - Notion AI & Morgan Stanley

## 1. Enterprise Example: Notion AI (Q&A Feature)

### Background & Context
**Notion** is a popular workspace productivity and knowledge-management application used by millions of teams globally. In 2023, Notion launched **Notion AI Q&A**, an intelligent assistant embedded inside every user's workspace.

---

## 2. How Notion Uses RAG to Deliver Superior Features

### The Technical Implementation
* **Workspace Indexing**: Notion automatically chunks and creates vector embeddings for every page, meeting note, project document, and task board created across a company's workspace.
* **Granular Permission Filtering**: When a team member asks Notion AI a question (e.g., *"What were the key decisions made in yesterday's product roadmap meeting?"*), Notion's RAG system performs vector search *strictly across pages that the specific user has permission to read*.
* **Dynamic Context Injection**: The most relevant document blocks are fetched from their vector database and passed as context to the LLM.

### Key Benefits Delivered by RAG
1. **Instant Retrieval of Internal Knowledge**: Employees do not need to manually search through hundreds of nested pages; RAG summarizes exact answers in seconds.
2. **Absolute Privacy & Data Security**: RAG allows enterprise data to remain in secure vector indices without leaking information across users or feeding proprietary corporate data back into base LLM training sets.
3. **Always Fresh & Up-to-Date**: The moment a user edits a document in Notion, the vector index updates, ensuring Notion AI answers reflect live project updates instantly.

---

## 3. Alternative Real-World Case Study: Morgan Stanley Wealth Management

* **Application**: Morgan Stanley built an internal assistant for 16,000+ financial advisors using OpenAI models and RAG.
* **Function**: It indexes over 100,000 financial reports, market analyses, and regulatory documents.
* **Value Addition**: Financial advisors can query complex investment guidelines or historical market insights in real-time during client calls, retrieving verbatim citations from compliance-verified documents.
