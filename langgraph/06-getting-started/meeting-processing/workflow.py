"""Grafo LangGraph para procesar notas de reuniones."""

from typing import TypedDict

from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.graph import END, START, StateGraph

from config import load_config

load_config()

# Definición del Estado
class State(TypedDict):
    notes: str
    participants: list[str]
    topics: list[str]
    action_items: list[str]
    minutes: str
    summary: str


llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite", temperature=0.3)


def ask(prompt: str) -> str:
    response = llm.invoke(prompt)
    if not isinstance(response.content, str) or not response.content.strip():
        raise RuntimeError("El modelo devolvió una respuesta vacía")
    return response.content.strip()


def split_response(content: str, separator: str) -> list[str]:
    content = content.replace("```", "")
    return [item.strip(" -*\t\r\n") for item in content.split(separator) if item.strip(" -*\t\r\n")]


def extract_participants(state: State) -> dict:
    response = ask(f"Extrae solo nombres de participantes, separados por comas, de estas notas:\n{state['notes']}")
    return {"participants": split_response(response, ",")}


def identify_topics(state: State) -> dict:
    response = ask(f"Extrae 3-5 temas principales separados por punto y coma:\n{state['notes']}")
    return {"topics": split_response(response, ";")}


def extract_actions(state: State) -> dict:
    response = ask(f"Extrae acciones acordadas separadas por |. Si no hay, responde 'No se identificaron acciones específicas'.\n{state['notes']}")
    if "No se identificaron" in response:
        return {"action_items": []}
    return {"action_items": split_response(response, "|")}


def generate_minutes(state: State) -> dict:
    prompt = f"""Genera una minuta formal de máximo 150 palabras.
Participantes: {', '.join(state['participants'])}
Temas: {', '.join(state['topics'])}
Acciones: {', '.join(state['action_items']) or 'No se definieron acciones específicas'}
Notas originales: {state['notes']}"""
    return {"minutes": ask(prompt)}


def create_summary(state: State) -> dict:
    prompt = f"Crea un resumen ejecutivo de máximo 30 palabras. Tema: {state['topics'][0] if state['topics'] else 'General'}. Acciones: {len(state['action_items'])}."
    return {"summary": ask(prompt)}


def create_workflow():
    graph = StateGraph(State)
    graph.add_node("extract_participants", extract_participants)
    graph.add_node("identify_topics", identify_topics)
    graph.add_node("extract_actions", extract_actions)
    graph.add_node("generate_minutes", generate_minutes)
    graph.add_node("create_summary", create_summary)
    graph.add_edge(START, "extract_participants")
    graph.add_edge("extract_participants", "identify_topics")
    graph.add_edge("identify_topics", "extract_actions")
    graph.add_edge("extract_actions", "generate_minutes")
    graph.add_edge("generate_minutes", "create_summary")
    graph.add_edge("create_summary", END)
    return graph.compile()
