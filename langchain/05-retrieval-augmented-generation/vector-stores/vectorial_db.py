import numpy as np
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from utils.env import load_env
from langchain_google_genai import GoogleGenerativeAIEmbeddings
load_env()


embeddings = GoogleGenerativeAIEmbeddings(model="gemini-embedding-2-preview")

texto_1 = "La capital de Francia en París"
texto_2 = "París es un nombre común para mascotas"

vector_1 = embeddings.embed_query(texto_1)
vector_2 = embeddings.embed_query(texto_2)

print(f"Dimensión de los vectores: {len(vector_1)}")

cos_sim = np.dot(vector_1,vector_2) / (np.linalg.norm(vector_1)* np.linalg.norm(vector_2))

print(f"Similitud coseno entre vectores: {cos_sim:.3f}")

print(f"Viendo la db vectorizada de vector1")
print(vector_1)