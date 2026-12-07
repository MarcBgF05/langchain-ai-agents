# 04 — CV Analyzer

## Purpose

A modular Streamlit application that extracts text from an uploaded candidate CV PDF and evaluates candidate-role fit against a job description using structured Gemini output.

## Concepts Demonstrated

- Clean separation of concerns across `models/`, `prompts/`, `services/`, `ui/`, and `utils/`
- PDF text extraction using `PyPDF2` (`services/pdf_processor.py`)
- Multi-criteria recruiter evaluation prompt (`prompts/cv_prompts.py`)
- Typed structured output (`AnalisisCV` Pydantic schema in `models/cv_model.py`) with `with_structured_output` (`services/cv_evaluator.py`)
- Two-column Streamlit dashboard displaying fit score, strengths, improvement areas, and hiring recommendation (`ui/streamlit_ui.py`)

## Prerequisites

- Python 3.10+
- Packages from root `requirements.txt` (`streamlit`, `langchain-google-genai`, `langchain-core`, `pydantic`, `PyPDF2`, `python-dotenv`)

## Setup

1. Activate the virtual environment with `requirements.txt` installed.
2. Create `langchain/04-cv-analyzer/.env` with your Gemini API key.

## Environment Variables

- `GOOGLE_API_KEY` or `GEMINI_API_KEY`: Required (loaded by `app.py` via `utils/env.py`).

## Run Command

From `langchain/04-cv-analyzer/`:

```powershell
streamlit run app.py
```

## Input Assets

- Interactive PDF CV uploaded by the user in the Streamlit sidebar/input panel, plus a text job description.

## Generated Artifacts

- Rendered in-app evaluation dashboard (`AnalisisCV` metrics and recommendations). No files are written to disk.
