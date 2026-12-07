# Embeddings

## Purpose

Introduces dense vector embeddings and measures semantic similarity between sentences using cosine similarity.

## Concepts Demonstrated

- Generating text vectors with `GoogleGenerativeAIEmbeddings` (`gemini-embedding-2-preview`)
- Inspecting vector dimensionality
- Computing cosine similarity with NumPy (`np.dot` / `np.linalg.norm`)

## Prerequisites

- Python 3.10+
- Packages from root `requirements.txt` (`numpy`, `langchain-google-genai`, `python-dotenv`)

## Setup

1. Activate the virtual environment with `requirements.txt` installed.
2. Ensure `langchain/05-retrieval-augmented-generation/.env` contains `GOOGLE_API_KEY` or `GEMINI_API_KEY`.

## Environment Variables

- `GOOGLE_API_KEY` or `GEMINI_API_KEY`: Required (loaded from `langchain/05-retrieval-augmented-generation/.env` via `utils/env.py`).

## Run Command

From `langchain/05-retrieval-augmented-generation/embeddings/`:

```powershell
python embeddings.py
```

## Input Assets

- Inline sample strings in `embeddings.py` (`quijote.pdf` is retained alongside as an optional local corpus).

## Generated Artifacts

- Console stdout displaying vector dimension and cosine similarity score. No files are written to disk.
