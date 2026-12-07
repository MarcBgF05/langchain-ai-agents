import os
from pathlib import Path
from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from pypdf import PdfReader
import sys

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

# documentos = []
# for archivo in archivos_contratos:
#     lector_pdf = PdfReader(str(archivo))
#     for numero_pagina, pagina in enumerate(lector_pdf.pages, start=1):
#         contenido = pagina.extract_text() or ""
#         if contenido.strip():
#             documentos.append(
#                 Document(
#                     page_content=contenido,
#                     metadata={
#                         "source": str(archivo),
#                         "page": numero_pagina,
#                     },
#                 )
#             )

# print(f"Se cargaron {len(documentos)} documentos desde el directorio")

# # Dividimos en chunks. 
# text_splitter = RecursiveCharacterTextSplitter( 
#     chunk_size=1000,
#     chunk_overlap =200
# )

# # Spliteando los documentos 
# docs_split = text_splitter.split_documents(documentos) # Acá están las interfaces que realizan la separación. 

# print(f"Se crearon {len(docs_split)} chunks de texto")


vector_store = Chroma(
    embedding_function=GoogleGenerativeAIEmbeddings(model="gemini-embedding-2-preview"),
    persist_directory=str(persistencia_path)
)

# Instanciamos retriever
retriever = vector_store.as_retriever( # Características que queremos que tenga
    search_type = "similarity",
    search_kwargs={"k":2}
)


# Consulta
consulta = "¿ Cuál es el inmueble que forma parte del contrato en el que participa María Jiménez Campos?"

#resultados = vector_store.similarity_search(consulta, k=3)
resultados = retriever.invoke(consulta)


print("Top 3 documentos más similares a la consulta: \n")

for i, doc in enumerate(resultados,start=1):
    print(f"Contenido: {doc.page_content}")
    print(f"Metadatos: {doc.metadata}")
