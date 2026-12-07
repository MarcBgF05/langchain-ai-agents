# 02 — LangChain Core Components

## Purpose

Explores LangChain's core building blocks: prompt templates, role-based message templates, conversation placeholders, runnables, parallel batch pipelines, and structured Pydantic outputs.

## Concepts Demonstrated

- `PromptTemplate` formatting (`prompt_templates.py`)
- `ChatPromptTemplate` for system/human message lists (`chat_prompt_templates.py`)
- `SystemMessagePromptTemplate` and `HumanMessagePromptTemplate` (`rol_prompt_templates.py`)
- `MessagesPlaceholder` for injecting chat history (`message_placeholders.py`)
- `RunnableLambda` sequential composition (`runnables.py`)
- `RunnableParallel` + `chain.batch()` for concurrent summarization and JSON sentiment analysis (`sentimental_analysis.py`)
- Interactive streaming Streamlit app with selectable Gemini models, temperature, and assistant personalities (`chat_prompt_templates_ST.py`)
- Structured outputs with Pydantic in [`structured-output/`](structured-output/README.md)

## Prerequisites

- Python 3.10+
- Packages from root `requirements.txt` (`langchain-core`, `langchain-google-genai`, `pydantic`, `streamlit`, `python-dotenv`)

## Setup

1. Activate the virtual environment with `requirements.txt` installed.
2. Create `langchain/02-core-components/.env` for scripts that call Gemini.

## Environment Variables

- `GOOGLE_API_KEY` or `GEMINI_API_KEY`: Required by `chat_prompt_templates_ST.py`, `sentimental_analysis.py`, `chat_prompt_templates.py`, `prompt_templates.py`, and `structured-output/output_parsers_2.py`.
- `message_placeholders.py`, `rol_prompt_templates.py`, and `runnables.py` run locally without API calls.

## Run Commands

From `langchain/02-core-components/`:

```powershell
python prompt_templates.py
python chat_prompt_templates.py
python rol_prompt_templates.py
python message_placeholders.py
python runnables.py
python sentimental_analysis.py
streamlit run chat_prompt_templates_ST.py
```

## Input Assets

- None (sample texts and conversation histories are defined inline).

## Generated Artifacts

- Console stdout output or local Streamlit session state. No files are written to disk.
