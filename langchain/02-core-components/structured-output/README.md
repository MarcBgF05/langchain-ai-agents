# 02b — Structured Output with Pydantic

## Purpose

Demonstrates how to enforce typed, schema-validated responses from Python dictionaries and Gemini models using Pydantic `BaseModel` and `with_structured_output`.

## Concepts Demonstrated

- Basic Pydantic `BaseModel` validation and JSON serialization (`output_parsers.py`)
- Binding a Pydantic schema (`analisys`) to `ChatGoogleGenerativeAI` via `.with_structured_output()` (`output_parsers_2.py`)

## Prerequisites

- Python 3.10+
- Packages from root `requirements.txt` (`pydantic`, `langchain-google-genai`, `python-dotenv`)

## Setup

1. Activate the virtual environment with `requirements.txt` installed.
2. Ensure `langchain/02-core-components/.env` contains a Gemini API key when running `output_parsers_2.py`.

## Environment Variables

- `GOOGLE_API_KEY` or `GEMINI_API_KEY`: Required by `output_parsers_2.py` (loaded from `langchain/02-core-components/.env`).
- `output_parsers.py` runs locally with no environment variables.

## Run Commands

From `langchain/02-core-components/structured-output/` (or from `langchain/02-core-components/`):

```powershell
python output_parsers.py
python output_parsers_2.py
```

## Input Assets

- None (sample user data and review text are defined inline).

## Generated Artifacts

- Console stdout displaying validated Pydantic objects and JSON output. No files are written to disk.
