from utils.env import load_env
from langchain_google_genai import ChatGoogleGenerativeAI

load_env()

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash",
    temperature=0.3,
)

pregunta = "¿En qué año llegó el hombre a la luna?"
print("Pregunta:", pregunta)

respuesta = llm.invoke(pregunta)
print("Respuesta del modelo:", respuesta.text)
