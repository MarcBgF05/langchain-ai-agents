# Legal Assistant (Hybrid RAG)

## Purpose

A Streamlit legal-assistant application that answers questions grounded strictly in Spanish lease contracts using **Chroma**, **Maximal Marginal Relevance (MMR)**, **MultiQueryRetriever**, and **EnsembleRetriever**.

## Concepts Demonstrated

- Full RAG architecture combining `config.py`, `prompts.py`, `rag_system.py`, `app.py`, and `utils/env.py`
- `GoogleGenerativeAIEmbeddings` (`gemini-embedding-001`) backed by persisted Chroma (`persistencia/`)
- Hybrid retrieval combining `MultiQueryRetriever` (over an MMR base retriever) and similarity search via `EnsembleRetriever`
- Grounded prompt engineering (`RAG_TEMPLATE` and `MULTI_QUERY_PROMPT`) with source file and page citations in the Streamlit sidebar/columns

## Prerequisites

- Python 3.10+
- Packages from root `requirements.txt` (`streamlit`, `langchain-chroma`, `chromadb`, `langchain-google-genai`, `langchain-classic`, `langchain-core`, `python-dotenv`)
- A persisted Chroma vector database in `persistencia/` (indexed from `contratos/` using `gemini-embedding-001`)

## Setup

1. Activate the virtual environment with `requirements.txt` installed.
2. Create `langchain/05-retrieval-augmented-generation/legal-assistant/.env` with your Gemini API key.
3. Ensure `./persistencia` contains the indexed contract embeddings before querying.

## Environment Variables

- `GOOGLE_API_KEY` or `GEMINI_API_KEY`: Required (loaded by `app.py` via `utils/env.py`).

## Run Command

From `langchain/05-retrieval-augmented-generation/legal-assistant/`:

```powershell
streamlit run app.py
```

## Input Assets

- `contratos/*.pdf`: Five Spanish lease contract PDFs (~145–160 KB each), tracked intentionally as lightweight learning inputs.

## Generated Artifacts

- `persistencia/`: Local Chroma vector store (`chroma.sqlite3` and index files), excluded from version control.
