from typing import TypedDict # Crea un diccionario
from langgraph.graph import StateGraph, START, END

# 1. Definir el esquema del estado. 
class State(TypedDict): # Establecemois los datos que se compoartirán entre nodos. Estructura general de los grafos. 
    texto_original: str
    texto_mayus: str
    longitud: int

# 2. Creamos el grafo de estado.
graph = StateGraph(State) # Referencia a la clase que se ha creado. 

# 3. Definir las funciones de los Nodos. 
def poner_mayusculas(state):
    texto = state['texto_original']
    return {
        "texto_mayus": texto.upper()
    } # Lo devuelve al State. 

def contar_caracteres(state):
    texto = state["texto_mayus"]
    return {
        "longitud": len(texto)
    }

# 4. Añadir los nodos al grafo.
graph.add_node("Mayus", poner_mayusculas)
graph.add_node("Contar", contar_caracteres)

# 5. Conectar los nodois en secuencia. 
graph.add_edge(START,"Mayus")
graph.add_edge("Mayus", "Contar")
graph.add_edge("Contar", END)

# 6. Compilar grafo
compiled_graph = graph.compile()

# 7. Invocar el grafo con un estado inicial (A veces no lo tiene)
estado_inicial = {
    "texto_original": "Hola mundo"
}

resultado = compiled_graph.invoke(estado_inicial)
print(resultado)