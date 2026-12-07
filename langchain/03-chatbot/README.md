# 03 — LangChain Streaming Chatbot

## Purpose

Implements an interactive Streamlit chatbot powered by Google Gemini and LCEL streaming, preserving conversation history in `st.session_state`.

## Concepts Demonstrated

- `PromptTemplate` + `ChatGoogleGenerativeAI` LCEL chain (`prompt_template | chat_model`)
- Token-by-token streaming via `cadena.stream(...)` with a live placeholder cursor
- Sidebar controls for `temperature` and `model_name` selection
- Conversational memory stored as `HumanMessage` and `AIMessage` objects in `st.session_state.mensajes`

## Prerequisites

- Python 3.10+
- Packages from root `requirements.txt` (`streamlit`, `langchain-google-genai`, `langchain-core`, `python-dotenv`)

## Setup

1. Activate the virtual environment with `requirements.txt` installed.
2. Create `langchain/03-chatbot/.env` with your Gemini API key.

## Environment Variables

- `GOOGLE_API_KEY` or `GEMINI_API_KEY`: Required (loaded by `utils/env.py`).

## Run Command

From `langchain/03-chatbot/`:

```powershell
streamlit run chatbot-agent.py
```

## Input Assets

- Interactive user chat messages submitted through the Streamlit UI.

## Generated Artifacts

- Ephemeral in-memory chat history in Streamlit `session_state`. No files are written to disk.
