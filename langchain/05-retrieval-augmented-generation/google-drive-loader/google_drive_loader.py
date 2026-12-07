# Official replacement for langchain_community.document_loaders
import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_google_community import GoogleDriveLoader

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

credentials_path = os.getenv("CREDENTIALS_PATH")
token_path = os.getenv("TOKEN_PATH")
folder_id = os.getenv("FOLDER_ID", "").split("?")[0].strip()

if not folder_id:
    raise ValueError("Falta configurar FOLDER_ID en el archivo .env")

if not credentials_path:
    raise ValueError("Falta configurar CREDENTIALS_PATH en el archivo .env")

os.environ.setdefault("GOOGLE_APPLICATION_CREDENTIALS", credentials_path)

# Keep the loader configuration unchanged
loader = GoogleDriveLoader(
    folder_id=folder_id,
    credentials_path=credentials_path,
    token_path=token_path,
    recursive=True
)

# Load files from Drive
documents = loader.load()

# Inspect the first document if the folder is not empty
if documents:
    print(f"Metadatos: {documents[0].metadata}")
    print(f"Contenido: {documents[0].page_content[:200]}") # Print the first 200 characters
else:
    print("No se encontraron documentos en la carpeta de Google Drive.")
