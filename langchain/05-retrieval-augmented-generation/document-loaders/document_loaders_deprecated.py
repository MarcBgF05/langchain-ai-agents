# from langchain_community.document_loaders import PyPDFLoader

# loader = PyPDFLoader("C:\\Desarrollo\\ai-agents\\seccion_5\\assets\\marcos-granillo-cv.pdf")

# docs = loader.load()

# print(dir(docs))

# Importación moderna que reemplaza a langchain_community
from pathlib import Path
from langchain_unstructured import UnstructuredLoader

# Apuntas a la ruta de tu CV
ruta_cv = str(Path(__file__).resolve().parent / "assets" / "marcos-granillo-cv.pdf")

# Cargamos el archivo de forma limpia
loader = UnstructuredLoader(ruta_cv)
docs = loader.load()

# Imprime los métodos y atributos del objeto Document
print(dir(docs[0])) 
