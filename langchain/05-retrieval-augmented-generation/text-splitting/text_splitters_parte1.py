import sys
from pathlib import Path
from pypdf import PdfReader
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_text_splitters import RecursiveCharacterTextSplitter

sys.path.append(str(Path(__file__).resolve().parent.parent))
from utils.env import load_env

load_env()

# 1. Load the PDF document and extract text natively
ruta_pdf = str(Path(__file__).resolve().parent / "quijote.pdf")
reader = PdfReader(ruta_pdf)

# Split the text into smaller chunks.
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size = 10000,
    chunk_overlap =200, # 200-character overlap to preserve context from the previous chunk.
)


chunks = text_splitter.split_documents(reader)


# full_text = ""
# for page in reader.pages:
#     texto_pagina = page.extract_text()
#     if texto_pagina:  # Evita errores si hay páginas vacías o imágenes
#         full_text += texto_pagina + "\n"


# 2. Pass the text to the LLM (using the current Gemini model)
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.2)
summaries = []

for chunk in chunks:
    response = llm.invoke(f"Haz un resumen de los puntos mas importantes del siguiente documento:\n\n{chunk.page_content}")
    summaries.append(response.content)

final_summary = llm.invoke(f"Combina y sintetiza estos resumenes en un resumen coherente y completo: {" ".join(summaries)} ")

print(final_summary.content)
