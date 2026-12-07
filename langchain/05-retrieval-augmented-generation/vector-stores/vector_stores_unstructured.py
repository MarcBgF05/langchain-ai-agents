import os
import sys
from pathlib import Path

from langchain_chroma import Chroma
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_unstructured import UnstructuredLoader
from langchain_google_genai import GoogleGenerativeAIEmbeddings

sys.path.append(str(Path(__file__).resolve().parent.parent))
from utils.env import load_env


load_env()

BASE_DIR = Path(__file__).resolve().parent
contratos_path = Path(
    os.getenv("CONTRATOS_PATH", BASE_DIR / "contratos")
).resolve()
persistencia_path = Path(
    os.getenv("PERSIST_DIRECTORY", BASE_DIR / "persistencia_unstructured")
).resolve()

if not contratos_path.is_dir():
    raise FileNotFoundError(f"No existe la carpeta de contratos: {contratos_path}")

archivos_contratos = sorted(contratos_path.glob("*.pdf"))
if not archivos_contratos:
    raise FileNotFoundError(f"No hay archivos PDF en: {contratos_path}")

# UnstructuredLoader recibe un archivo individual, por eso se carga cada PDF
# por separado y se combinan los documentos resultantes.
documentos = []
for archivo in archivos_contratos:
    loader = UnstructuredLoader(str(archivo))
    documentos.extend(loader.load())

print(f"Se cargaron {len(documentos)} elementos desde {len(archivos_contratos)} PDFs")

# Proceso de embebimiento.
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200,
)
docs_split = text_splitter.split_documents(documentos)

print(f"Se crearon {len(docs_split)} chunks de texto")

persistencia_path.mkdir(parents=True, exist_ok=True)

vector_store = Chroma.from_documents(
    docs_split,
    embedding=GoogleGenerativeAIEmbeddings(model="gemini-embedding-2-preview"),
    persist_directory=str(persistencia_path),
)

consulta = (
    "¿ Cuál es el inmueble que forma parte del contrato en el que participa María Jiménez Campos?"
)
resultados = vector_store.similarity_search(consulta, k=3)

print("Top 3 documentos más similares a la consulta:\n")
for i, doc in enumerate(resultados, start=1):
    print(f"Resultado {i}")
    print(f"Contenido: {doc.page_content}")
    print(f"Metadatos: {doc.metadata}\n")
