# Reemplazo oficial de langchain_community.document_loaders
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

# La configuración se mantiene igual
loader = GoogleDriveLoader(
    folder_id=folder_id,
    credentials_path=credentials_path,
    token_path=token_path,
    recursive=True
)

# Cargamos los archivos
documents = loader.load()

# Inspeccionar el primer documento si la carpeta no está vacía
if documents:
    print(f"Metadatos: {documents[0].metadata}")
    print(f"Contenido: {documents[0].page_content[:200]}") # Imprime los primeros 200 caracteres
else:
    print("No se encontraron documentos en la carpeta de Google Drive.")
