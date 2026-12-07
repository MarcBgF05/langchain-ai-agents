import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from utils.env import load_env
from pydantic import BaseModel, Field
from langchain_google_genai import ChatGoogleGenerativeAI

load_env()

# Modelo pydantic
class analisys(BaseModel):
    summary: str =Field(description="Resumen breve del texto")
    feeling: str = Field(description="Sentimiento del texto (Positvo, neutro o negativo)")


llm = ChatGoogleGenerativeAI(
    model="gemini-3-flash-preview",
    temperature = 0.7
)

structured_llm = llm.with_structured_output(analisys)

text = "Me encantó la nueva película de acción, tiene muchos efectos especiales y emoción"

result = structured_llm.invoke(
    f"Analiza el siguiente texto: {text}"
)

print(result)
