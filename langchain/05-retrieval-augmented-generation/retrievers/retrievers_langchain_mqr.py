import os
from pathlib import Path
from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from pypdf import PdfReader
import sys

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_classic.retrievers.multi_query import MultiQueryRetriever 

sys.path.append(str(Path(__file__).resolve().parent.parent))
from utils.env import load_env

load_env()

BASE_DIR = Path(__file__).resolve().parent
contratos_path = Path(
    os.getenv("CONTRATOS_PATH", BASE_DIR / "contratos")
).resolve()
persistencia_path = Path(
    os.getenv("PERSIST_DIRECTORY", BASE_DIR / "persistencia")
).resolve()

if not contratos_path.exists():
    raise FileNotFoundError(f"No existe la carpeta de contratos: {contratos_path}")

persistencia_path.mkdir(parents=True, exist_ok=True)

archivos_contratos = sorted(contratos_path.glob("*.pdf"))
if not archivos_contratos:
    raise FileNotFoundError(f"No hay archivos PDF en: {contratos_path}")

llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash", temperature=0)

# A ver
vector_store = Chroma(
    embedding_function=GoogleGenerativeAIEmbeddings(model="gemini-embedding-2-preview"),
    persist_directory=str(persistencia_path)
)

# Instanciamos retriever
base_retriever = vector_store.as_retriever( # Características que queremos que tenga
    search_type = "similarity",
    search_kwargs={"k":2}
)

# Definimos el retriever avanzado.
retriever = MultiQueryRetriever.from_llm(
    retriever=base_retriever,
    llm=llm
)


# Consulta
consulta = "¿ Cuál es el inmueble que forma parte del contrato en el que participa María Jiménez Campos?"

#resultados = vector_store.similarity_search(consulta, k=3)
resultados = retriever.invoke(consulta)


print("Top 2 documentos más similares a la consulta: \n")

for i, doc in enumerate(resultados,start=1):
    print(f"Contenido: {doc.page_content}")
    print(f"Metadatos: {doc.metadata}")
