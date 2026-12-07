# Retrievers

## Purpose

Demonstrates LangChain's `Retriever` abstraction over a persisted Chroma vector store, progressing from basic similarity retrieval to LLM-backed query expansion with `MultiQueryRetriever`.

## Concepts Demonstrated

- Wrapping a persisted `Chroma` store with `as_retriever(search_type="similarity", search_kwargs={"k": 2})` (`retrievers_langchain.py`)
- Multi-perspective query rewriting using `MultiQueryRetriever.from_llm()` and `ChatGoogleGenerativeAI` (`retrievers_langchain_mqr.py`)
- Conceptual overview of `ContextualCompressionRetriever`, `EnsembleRetriever`, `ParentDocumentRetriever`, `SelfQueryRetriever`, `TimeWeightedVectorStoreRetriever`, and MMR

## Prerequisites

- Python 3.10+
- Packages from root `requirements.txt` (`langchain-chroma`, `chromadb`, `langchain-google-genai`, `langchain-classic`, `pypdf`, `python-dotenv`)
- A populated Chroma index in `persistencia/` (for example, generated via `../vector-stores/vector_stores.py` or pointing `PERSIST_DIRECTORY` to an existing Chroma store)

## Setup

1. Activate the virtual environment with `requirements.txt` installed.
2. Ensure `langchain/05-retrieval-augmented-generation/.env` contains `GOOGLE_API_KEY` or `GEMINI_API_KEY`.
3. Optionally populate `./persistencia` by indexing `contratos/` first.

## Environment Variables

- `GOOGLE_API_KEY` or `GEMINI_API_KEY`: Required (loaded from `langchain/05-retrieval-augmented-generation/.env` via `utils/env.py`).
- `CONTRATOS_PATH`: Optional path to contract PDFs (defaults to `./contratos`).
- `PERSIST_DIRECTORY`: Optional path to Chroma persistence (defaults to `./persistencia`).

## Run Commands

From `langchain/05-retrieval-augmented-generation/retrievers/`:

```powershell
python retrievers_langchain.py
python retrievers_langchain_mqr.py
```

## Input Assets

- `contratos/*.pdf`: Five Spanish lease contract PDFs (~145–160 KB each), tracked intentionally as lightweight learning inputs.

## Generated Artifacts

- `persistencia/` directory (created if missing, gitignored). When populated, stores local Chroma embeddings (`chroma.sqlite3` and segment directories).
