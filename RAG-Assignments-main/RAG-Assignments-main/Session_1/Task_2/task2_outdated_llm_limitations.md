# Session 1 - Task 2: Limitations of Outdated LLM Knowledge

## Scenario: Chatting with a Travel Assistant Bot (Trained in 2022)

Imagine using a travel assistant bot powered by a base Large Language Model whose training dataset cut off in **2022**. The bot lacks access to real-time internet browsing or retrieval systems (RAG).

---

## 3 Specific Questions the Bot Would Struggle to Answer

### 1. IRCTC Train Schedule & Live Status Query
> **User Question**: *"Is the Vande Bharat Express from New Delhi to Varanasi running on time today (September 16, 2024), and what is the current ticket availability for Executive Class on Train No. 22436 tomorrow?"*

* **Why the bot struggles**:
  * **Dynamic & Real-Time Data**: Live train running status, track delays, platform changes, and seat seat quota availability change second-by-second.
  * **New Routes Post-2022**: Dozens of new Vande Bharat and Amrit Bharat train routes, schedule revisions, and seat quota changes were introduced after 2022.

### 2. IPL 2024 Final Result & Squad Information
> **User Question**: *"Which team won IPL 2024, who won the Orange Cap, and how many runs did Sunrisers Hyderabad score in the final match?"*

* **Why the bot struggles**:
  * **Temporal Knowledge Cutoff**: The IPL 2024 season occurred long after the model's 2022 training cutoff.
  * **Hallucination Risk**: The LLM will either admit it does not know or confidently generate false results (hallucinating winner/player stats based on pre-2022 IPL patterns).

### 3. IRCTC Special Event / Holiday Special Train Inquiry
> **User Question**: *"Are there any special IRCTC Tatkal trains operating for Maha Kumbh Mela or Diwali 2024 from Mumbai to Prayagraj, and what are their departure timings?"*

* **Why the bot struggles**:
  * **Temporary / Seasonal Updates**: IRCTC announces temporary festival trains and revised Tatkal booking rules on short notice. A static 2022 model has no record of 2024 seasonal notifications.

---

## Why Outdated LLM Knowledge is a Critical Problem in Travel & Booking Assistants

1. **Severe Inaccuracy & Misinformation**: Users relying on outdated schedules may miss trains, arrive at wrong platforms, or make travel arrangements based on defunct fares or retired routes.
2. **Financial Loss & Friction**: Recommending outdated ticket prices or non-existent trains leads to failed transactions, booking errors, and customer dissatisfaction.
3. **Inability to Adapt to Real-World Changes**: Weather disruptions, maintenance blocks, emergency track diversions, and schedule alterations cannot be encoded into static weights during training.
4. **Conclusion**: RAG solves this fundamental flaw by decoupling *reasoning ability* (the LLM) from *factual knowledge storage* (the real-time IRCTC / IPL database), ensuring answers are anchored in current ground-truth data.
