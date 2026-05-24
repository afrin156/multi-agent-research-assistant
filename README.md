# Multi-Agent Research Assistant

An AI-powered research assistant built with multi-agent architecture and RAG pipeline.

## What it does
- Takes a complex research question from the user
- Coordinator agent breaks it into sub-questions
- Retrieval agent searches documents using semantic search
- Summary agent summarises retrieved chunks
- Synthesis agent writes a final comprehensive answer

## Tech Stack
- **LangGraph** — Multi-agent orchestration
- **LangChain** — LLM interactions
- **FAISS** — Vector store for semantic search
- **HuggingFace** — Free local embeddings
- **Groq** — Free LLM (Llama 3)
- **AWS S3** — Cloud document storage
- **Streamlit** — User interface
- **Python** — Core language

## How to Run

1. Clone the repo
2. Create virtual environment
3. Install dependencies
4. Create `.env` file with your keys
5. Run the app
   ## Architecture
User Query → Coordinator Agent → Retrieval Agent → Summary Agent → Synthesis Agent → Final Answer
