# from langchain_community.document_loaders import PyPDFLoader

# loader = PyPDFLoader("C:\\Desarrollo\\ai-agents\\seccion_5\\assets\\marcos-granillo-cv.pdf")

# docs = loader.load()

# print(dir(docs))

# Modern import replacing langchain_community
from pathlib import Path
from langchain_unstructured import UnstructuredLoader

# Point to the CV path
ruta_cv = str(Path(__file__).resolve().parent / "assets" / "marcos-granillo-cv.pdf")

# Load the file cleanly
loader = UnstructuredLoader(ruta_cv)
docs = loader.load()

# Print methods and attributes of the Document object
print(dir(docs[0])) 
