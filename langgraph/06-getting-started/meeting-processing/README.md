# Meeting Processing System (LangGraph)

## Purpose

Processes meeting audio, video, or text transcripts through a five-node **LangGraph** workflow to extract participants, discussion topics, agreed action items, formal meeting minutes, and an executive summary.

## Concepts Demonstrated

- Modular separation across `config.py`, `transcription.py`, `workflow.py`, and `main.py` (with the original monolithic script preserved in `meeting_processor_langgraph.py`)
- Multimodal media upload, polling (`ACTIVE` / `FAILED`), Spanish transcription, and `finally` remote cleanup via the **Gemini Files API** (`google-genai`)
- Sequential `StateGraph` orchestration (`extract_participants -> identify_topics -> extract_actions -> generate_minutes -> create_summary`) using `ChatGoogleGenerativeAI`
- Desktop file-picker integration via `tkinter.filedialog`

## Prerequisites

- Python 3.10+
- Packages from root `requirements.txt` (`langgraph`, `langchain-google-genai`, `google-genai`, `python-dotenv`)
- Tkinter available in the Python environment
- A valid Gemini API key

## Setup

1. Activate the virtual environment with `requirements.txt` installed.
2. Create `langgraph/06-getting-started/meeting-processing/.env` (see root `.env.example`).
3. Supply a local meeting recording or transcript file when prompted by the file picker (for example, a local `Simulacion_reunion.mp4` file—excluded from version control due to media size).

## Environment Variables

- `GEMINI_API_KEY` or `GOOGLE_API_KEY`: Required (loaded by `config.py` for `main.py` and by `utils/env.py` for `meeting_processor_langgraph.py`).
- `VIDEO_PATH`: Optional local path reference for your test media file.

## Run Commands

From `langgraph/06-getting-started/meeting-processing/`:

```powershell
python main.py
```

Or to run the original single-file reference version:

```powershell
python meeting_processor_langgraph.py
```

## Input Assets

- Supported multimedia formats: `.mp4`, `.mov`, `.m4a`, `.mp3`, `.wav`, `.mkv`, `.webm` (uploaded temporarily to Gemini Files API and deleted after transcription).
- Supported text formats: `.txt`, `.md` (read locally).
- **Note on local test video**: `Simulacion_reunion.mp4` is intentionally excluded from Git via `.gitignore` (`*.mp4`). Provide your own local audio/video or transcript file when running the file picker.

## Generated Artifacts

- Console stdout report listing participants, topics, action items, formal minutes, and executive summary. No output files are written to disk.
