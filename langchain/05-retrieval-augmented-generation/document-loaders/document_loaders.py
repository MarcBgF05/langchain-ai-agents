from pathlib import Path
from pypdf import PdfReader
from langchain_core.documents import Document


ruta_cv = str(Path(__file__).resolve().parent / "assets" / "marcos-granillo-cv.pdf")

# Leer el archivo nativamente
reader = PdfReader(ruta_cv)
texto_completo = ""

for page in reader.pages:
    texto_completo += page.extract_text() + "\n"

# Creamos el objeto Document oficial del núcleo moderno de LangChain
doc = Document(
    page_content=texto_completo,
    metadata={"source": ruta_cv, "tipo": "cv"}
)

# Ahora tienes la estructura compatible sin warnings de deprecación
print(doc.page_content[:200]) # Ver los primeros 200 caracteres
