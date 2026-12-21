# Session 1 - Task 4: Comparison Matrix (RAG vs. Fine-tuning vs. Prompt Engineering)

## Comparison Table

| Metric / Dimension | Retrieval-Augmented Generation (RAG) | Fine-tuning | Prompt Engineering |
| :--- | :--- | :--- | :--- |
| **Cost** | **Low to Moderate**<br>Requires vector database indexing and embedding API calls. No expensive GPU training cluster needed. | **High**<br>Requires dedicated GPU clusters (A100/H100), curated dataset training runs, and ongoing model hosting/serving costs. | **Very Low**<br>Zero training cost; only standard LLM inference token cost per API request. |
| **Data Freshness** | **Real-Time / Instant**<br>Knowledge is updated continuously by adding/updating document vectors in the vector DB without retraining. | **Static / Delayed**<br>Knowledge is frozen as of the last training run date. Requires full re-training / fine-tuning to update data. | **Static / Context Limited**<br>Limited to data supplied inside the immediate prompt context window or base model memory. |
| **Use Case Example** | **Zomato Customer Support & Live Policy Assistant**<br>Answering user queries about order status, refund policies, restaurant menus, and allergen lists using live DB records. | **BloombergGPT / Medical Diagnostic LLM**<br>Adapting a general model to master medical terminology, legal draft writing style, or proprietary code syntax. | **Copywriting Helper / Format Converter**<br>Instructing ChatGPT using Few-Shot prompts to reformat messy customer text into JSON format. |
| **Speed of Implementation** | **Fast (Hours to Days)**<br>Set up an embedding pipeline and vector DB (e.g., ChromaDB, FAISS) and connect to standard LLM API. | **Slow (Weeks to Months)**<br>Requires data collection, cleaning, formatting (JSONL), hyperparameter tuning, training, and evaluation. | **Immediate (Minutes)**<br>Write, test, and iterate on system prompt strings in minutes. |

---

## Detailed Comparative Analysis

1. **Prompt Engineering**: Best for quick prototyping, task formatting, and reasoning tasks where no external specialized knowledge is required.
2. **Fine-Tuning**: Best for modifying model *behavior*, *style*, *tone*, or teaching specialized vocabulary. It is expensive and ineffective for real-time knowledge retrieval.
3. **RAG**: Best for *knowledge-intensive tasks* where facts change frequently, zero hallucination is critical, and enterprise documents must be cited accurately.
