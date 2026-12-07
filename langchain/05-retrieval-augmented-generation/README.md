# 05 — Retrieval-Augmented Generation (RAG)

## Purpose

Covers the complete Retrieval-Augmented Generation pipeline in LangChain—from loading local PDFs and Google Drive files to splitting, embedding, vector indexing in Chroma, advanced retrieval strategies, and a Streamlit legal-contract RAG assistant.

## Concepts Demonstrated

- Grounding LLMs on external documents beyond pretraining cutoffs
- Document loading (`pypdf`, `UnstructuredLoader`, `GoogleDriveLoader`)
- Chunking (`RecursiveCharacterTextSplitter`)
- Vector embeddings (`GoogleGenerativeAIEmbeddings`) and cosine similarity
- Persistent vector storage (`langchain-chroma` / `chromadb`)
- Retrieval strategies: similarity search, MMR, `MultiQueryRetriever`, and `EnsembleRetriever`

## Submodules

1. **[document-loaders](document-loaders/README.md)**: PDF loading with `pypdf` vs. `UnstructuredLoader`.
2. **[text-splitting](text-splitting/README.md)**: Chunking a PDF book and map-reduce summarization with Gemini.
3. **[embeddings](embeddings/README.md)**: Generating embeddings and computing cosine similarity.
4. **[vector-stores](vector-stores/README.md)**: Indexing rental contract PDFs into Chroma and running similarity queries.
5. **[retrievers](retrievers/README.md)**: Querying a persisted Chroma store via `as_retriever()` and `MultiQueryRetriever`.
6. **[google-drive-loader](google-drive-loader/README.md)**: Loading files from a Google Drive folder using OAuth credentials.
7. **[legal-assistant](legal-assistant/README.md)**: End-to-end Streamlit RAG application combining MMR, `MultiQueryRetriever`, and `EnsembleRetriever` over Spanish lease contracts.

## Prerequisites

- Python 3.10+
- Packages from root `requirements.txt`

## Setup

1. Activate the virtual environment with `requirements.txt` installed.
2. Create `langchain/05-retrieval-augmented-generation/.env` with your Gemini API key (shared by submodules importing `utils/env.py`). Module-specific `.env` files are noted in each submodule README.

## Environment Variables

- `GOOGLE_API_KEY` or `GEMINI_API_KEY`: Required by submodules calling Gemini models or embeddings.

## Run Command

Run individual exercises from their respective submodule directories (see each submodule's `README.md`).

## Input Assets

- Sample PDFs (`marcos-granillo-cv.pdf`, `quijote.pdf`, and five rental contracts in `contratos/`) are tracked as lightweight learning inputs for reproducible execution.

## Generated Artifacts

- Local Chroma vector databases (`persistencia/`, `persistencia_unstructured/`) and Google OAuth tokens (`token.json`) are generated locally at runtime and excluded from version control.
