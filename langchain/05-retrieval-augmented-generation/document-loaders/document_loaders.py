from pathlib import Path
from pypdf import PdfReader
from langchain_core.documents import Document


ruta_cv = str(Path(__file__).resolve().parent / "assets" / "marcos-granillo-cv.pdf")

# Read the PDF file natively
reader = PdfReader(ruta_cv)
texto_completo = ""

for page in reader.pages:
    texto_completo += page.extract_text() + "\n"

# Create the official Document object from LangChain Core
doc = Document(
    page_content=texto_completo,
    metadata={"source": ruta_cv, "tipo": "cv"}
)

# Compatible structure without deprecation warnings
print(doc.page_content[:200]) # Preview the first 200 characters
