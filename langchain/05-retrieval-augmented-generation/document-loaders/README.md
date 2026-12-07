# Document Loaders

## Purpose

Demonstrates loading PDF documents into LangChain `Document` objects using native `pypdf` extraction as well as `UnstructuredLoader`.

## Concepts Demonstrated

- Extracting page text with `pypdf.PdfReader` and wrapping it in `langchain_core.documents.Document` (`document_loaders.py`)
- Replacing legacy `langchain_community.document_loaders.PyPDFLoader` with `langchain_unstructured.UnstructuredLoader` (`document_loaders_deprecated.py`)

## Prerequisites

- Python 3.10+
- Packages from root `requirements.txt` (`pypdf`, `langchain-core`, `langchain-unstructured`, `unstructured[pdf]`, `unstructured-inference`)

## Setup

1. Activate the virtual environment with `requirements.txt` installed.
2. Ensure `assets/marcos-granillo-cv.pdf` is present (already tracked in this directory).

## Environment Variables

- None required (both scripts run locally without API calls).

## Run Commands

From `langchain/05-retrieval-augmented-generation/document-loaders/`:

```powershell
python document_loaders.py
python document_loaders_deprecated.py
```

## Input Assets

- `assets/marcos-granillo-cv.pdf` (34 KB sample CV PDF, tracked intentionally as a lightweight learning input).

## Generated Artifacts

- Console stdout output showing extracted text preview or `Document` attributes. No files are written to disk.
