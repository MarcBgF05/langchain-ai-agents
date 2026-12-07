# Google Drive Loader

## Purpose

Demonstrates ingesting documents directly from a Google Drive folder into LangChain `Document` objects using `GoogleDriveLoader` and OAuth credentials.

## Concepts Demonstrated

- Configuring `langchain_google_community.GoogleDriveLoader` with environment-driven paths (`google_drive_loader.py`)
- Legacy `langchain_community.document_loaders.GoogleDriveLoader` reference (`google_drive_loader_basic.py`)
- Recursive Google Drive folder traversal and metadata inspection

## Prerequisites

- Python 3.10+
- Packages from root `requirements.txt` (`langchain-google-community`, `langchain-community`, `python-dotenv`, plus Google API client dependencies)
- A Google Cloud project with the Google Drive API enabled and an OAuth desktop `credentials.json` file

## Setup

1. Place your OAuth client secret file locally (e.g., `credentials.json`, ignored by Git).
2. Create `langchain/05-retrieval-augmented-generation/google-drive-loader/.env` (see root `.env.example`).

## Environment Variables

- `CREDENTIALS_PATH`: Path to your local OAuth `credentials.json` file.
- `TOKEN_PATH`: Path where `token.json` should be read/stored after OAuth consent.
- `FOLDER_ID`: Target Google Drive folder ID.

## Run Command

From `langchain/05-retrieval-augmented-generation/google-drive-loader/`:

```powershell
python google_drive_loader.py
```

## Input Assets

- Remote files stored inside the configured Google Drive `FOLDER_ID`.
- Local `credentials.json` (excluded from version control).

## Generated Artifacts

- `token.json`: Local OAuth refresh/access token generated on first authentication (excluded from version control).
