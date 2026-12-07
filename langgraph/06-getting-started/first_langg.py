from typing import TypedDict # Defines a typed dictionary schema
from langgraph.graph import StateGraph, START, END

# 1. Define the state schema.
class State(TypedDict): # Defines data shared across graph nodes.
    texto_original: str
    texto_mayus: str
    longitud: int

# 2. Create the state graph.
graph = StateGraph(State) # Reference to the State schema class.

# 3. Define node functions.
def poner_mayusculas(state):
    texto = state['texto_original']
    return {
        "texto_mayus": texto.upper()
    } # Returns partial update to State.

def contar_caracteres(state):
    texto = state["texto_mayus"]
    return {
        "longitud": len(texto)
    }

# 4. Add nodes to the graph.
graph.add_node("Mayus", poner_mayusculas)
graph.add_node("Contar", contar_caracteres)

# 5. Connect nodes sequentially.
graph.add_edge(START,"Mayus")
graph.add_edge("Mayus", "Contar")
graph.add_edge("Contar", END)

# 6. Compile graph
compiled_graph = graph.compile()

# 7. Invoke the graph with an initial state (optional if graph has no inputs)
estado_inicial = {
    "texto_original": "Hola mundo"
}

resultado = compiled_graph.invoke(estado_inicial)
print(resultado)