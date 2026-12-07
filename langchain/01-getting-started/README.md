# 01 — LangChain Getting Started

## Purpose

Introduces basic LLM calls, prompt templates chained with LangChain Expression Language (LCEL), and an initial Streamlit chat interface.

## Concepts Demonstrated

- Environment loading via `utils/env.py` (`load_env` and `load_dotenv`)
- Basic model invocation with `ChatGoogleGenerativeAI` (`agent.py`)
- Dynamic `PromptTemplate` composed with `|` (`template.py`)
- Streaming chat UI with `st.session_state` memory using `ChatOpenAI` (`streamlit_chatbot_copy.py`)

## Prerequisites

- Python 3.10+
- Packages from root `requirements.txt` (`langchain-google-genai`, `langchain-core`, `langchain-openai`, `streamlit`, `python-dotenv`)

## Setup

1. Ensure the root virtual environment is active and dependencies are installed.
2. Create `langchain/01-getting-started/.env` (see root `.env.example`).

## Environment Variables

- `GOOGLE_API_KEY` or `GEMINI_API_KEY`: Required by `agent.py` and `template.py`.
- `OPENAI_API_KEY`: Required by `streamlit_chatbot_copy.py`.

## Run Commands

From `langchain/01-getting-started/`:

```powershell
python agent.py
python template.py
streamlit run streamlit_chatbot_copy.py
```

## Input Assets

- None (prompts and sample questions are defined inline).

## Generated Artifacts

- Console stdout output (`agent.py`, `template.py`) or local Streamlit session state (`streamlit_chatbot_copy.py`). No files are written to disk.
