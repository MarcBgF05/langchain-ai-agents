# 06 — LangGraph Getting Started

## Purpose

Introduces **LangGraph**'s stateful graph execution model (`StateGraph`), contrasting cyclic/shared-state workflows against linear LangChain chains, and includes both a minimal introductory graph (`first_langg.py`) and a full meeting-processing application (`meeting-processing/`).

## Concepts Demonstrated

- Shared typed state (`TypedDict`) across nodes (`State`)
- Node functions returning partial state updates (`State -> PartialState`)
- Directed sequential edges (`START -> Mayus -> Contar -> END`) and `graph.compile().invoke(...)` (`first_langg.py`)
- Multi-step LLM orchestration in [`meeting-processing/`](meeting-processing/README.md)

## Prerequisites

- Python 3.10+
- Packages from root `requirements.txt` (`langgraph`, plus Gemini/dotenv packages for `meeting-processing/`)

## Setup

1. Activate the virtual environment with `requirements.txt` installed.
2. No API key is needed for `first_langg.py`; see `meeting-processing/README.md` for the meeting processor setup.

## Environment Variables

- None required for `first_langg.py`.
- `GEMINI_API_KEY` or `GOOGLE_API_KEY` required for `meeting-processing/`.

## Run Command

From `langgraph/06-getting-started/`:

```powershell
python first_langg.py
```

## Input Assets

- Inline initial state (`{"texto_original": "Hola mundo"}`) in `first_langg.py`.

## Generated Artifacts

- Console stdout printing the final graph state (`{'texto_original': 'Hola mundo', 'texto_mayus': 'HOLA MUNDO', 'longitud': 10}`). No files are written to disk.
