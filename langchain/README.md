# LangChain Learning Path

This section covers Modules `01` through `05`, progressing from basic Gemini invocations and LCEL chains to interactive Streamlit applications and a full Retrieval-Augmented Generation (RAG) legal assistant.

## Chronological Modules

1. **[01 — Getting Started](01-getting-started/README.md)**: Direct LLM calls with `ChatGoogleGenerativeAI`, `PromptTemplate` with LCEL (`|`), and an introductory Streamlit chatbot.
2. **[02 — Core Components](02-core-components/README.md)**: `PromptTemplate`, `ChatPromptTemplate`, `SystemMessagePromptTemplate` / `HumanMessagePromptTemplate`, `MessagesPlaceholder`, `RunnableLambda`, `RunnableParallel`, and **[Structured Output](02-core-components/structured-output/README.md)** with Pydantic.
3. **[03 — Chatbot](03-chatbot/README.md)**: Streaming conversational assistant built with Gemini, LCEL, and `st.session_state` memory.
4. **[04 — CV Analyzer](04-cv-analyzer/README.md)**: Multi-module Streamlit application extracting PDF text with `PyPDF2` and evaluating candidates against job descriptions using structured Pydantic output.
5. **[05 — Retrieval-Augmented Generation](05-retrieval-augmented-generation/README.md)**: End-to-end RAG curriculum covering document loaders, text splitters, embeddings, Chroma vector stores, retrievers, Google Drive ingestion, and a hybrid RAG legal contract assistant.
