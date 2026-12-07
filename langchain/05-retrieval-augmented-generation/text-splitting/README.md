# Text Splitting

## Purpose

Demonstrates splitting a multi-page PDF document into overlapping chunks with `RecursiveCharacterTextSplitter` and summarizing chunks sequentially and globally with Gemini.

## Concepts Demonstrated

- Why chunking is needed for LLM context windows, retrieval accuracy, and storage efficiency
- `RecursiveCharacterTextSplitter` with `chunk_size=10000` and `chunk_overlap=200`
- Map-reduce style summarization using `ChatGoogleGenerativeAI`

## Prerequisites

- Python 3.10+
- Packages from root `requirements.txt` (`pypdf`, `langchain-text-splitters`, `langchain-google-genai`, `python-dotenv`)

## Setup

1. Activate the virtual environment with `requirements.txt` installed.
2. Ensure `langchain/05-retrieval-augmented-generation/.env` contains `GOOGLE_API_KEY` or `GEMINI_API_KEY`.

## Environment Variables

- `GOOGLE_API_KEY` or `GEMINI_API_KEY`: Required (loaded from `langchain/05-retrieval-augmented-generation/.env` via `utils/env.py`).

## Run Command

From `langchain/05-retrieval-augmented-generation/text-splitting/`:

```powershell
python text_splitters_parte1.py
```

## Input Assets

- `quijote.pdf` (~1.1 MB sample PDF, tracked intentionally as a lightweight learning input).

## Generated Artifacts

- Console stdout output with the synthesized summary. No files are written to disk.
