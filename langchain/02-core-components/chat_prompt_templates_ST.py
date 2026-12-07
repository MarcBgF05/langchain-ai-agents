import streamlit as st
from utils.env import load_env
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
load_env()



# Prompt de sistemas y prompt de usuario.
# Al usar conversación, usamos Chatprompttemplate, nos permite tener una lista
# de mensajes que se corresponderán en distintos roles. 

# ChatTemplate
# Configuración inicial de la app.
st.set_page_config(
    page_title="Gemini de Temu",
    page_icon="🤖"
)

st.title("🤖 Gemini de temu")
st.markdown("Este es un **Gemini de temu** crack")

# Configuración de langchain.
chat_model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash",
    temperature=0.5
)


def extraer_texto(contenido):
    """Convierte la respuesta de Gemini/LangChain en texto visible para Streamlit."""
    if isinstance(contenido, str):
        return contenido

    if isinstance(contenido, list):
        partes = []
        for item in contenido:
            if isinstance(item, dict) and item.get("type") == "text":
                partes.append(item.get("text", ""))
            elif isinstance(item, str):
                partes.append(item)
        return "\n".join(parte for parte in partes if parte)

    return str(contenido)

# Memoria. - La mantendremos a través de Streamlit -> Diccionario session.state 

# Sidebar de modelos y temperatura: 
with st.sidebar:
    st.header("Configuración")
    temperature = st.slider("Temperatura", 0.0, 1.0, 0.5, 0.1)
    model_name = st.selectbox("Modelo", ["gemini-3.6-flash", "gemini-3.5-flash", "gemini-3.5-flash-lite"])

    # Personalidad configurable.
    personalidad = st.selectbox(
        "Personalidad del Asistente",
        [
            "Útil y amigable",
            "Profesional y formal",
            "Casual y relajado",
            "Experto técnico",
            "Creativo y divertido"
        ]
    )
    
    # Recrear el modelo con nuevos parámetros
    chat_model = ChatGoogleGenerativeAI(model=model_name, temperature=temperature)

    # Definición de mensajes del sistema según personalidad
    system_messages = {
        "Útil y amigable": "Eres un asistente útil y amigable. Responde de manera clara y concisa" ,
        "Profesional y formal":"Eres un asistente profesional y formal. Proporciona respuestas precisas y bien estructuradas.",
        "Casual y relajado": "Eres un asistente casual y relajado. Habla de forma natural y amigable, como un buen amigo",
        "Experto técnico":"Eres un assistente experto técnico,. Proporciona respuestas detallads con precisión técnica",
        "Creativo y divertido": "Eres un asistente  creativo y divertido. Usa analogías, ejemplois creativos  y mantén un tono alegre"

    }

    # Crear el template de prompt con comportamiento específico
    chat_prompt = ChatPromptTemplate.from_messages([
    ("system","Eres un asistente útil y amigable, Responde de manera clara y concisa"),
    # Historial y mensaje actual - manejado como texto formateado.
    ("human", "Historial de la conversación:\n{historial}\n\nPregunta actual: {mensaje}")
    ])

    # Cadena LCEL
    cadena = chat_prompt | chat_model

# Inicializar el historial de mensajes
if "mensajes" not in st.session_state:
    st.session_state.mensajes = []

# Si ya hay mensajes (Ya interactuamos con el chatbot) - Streamlit reejecuta el programa cada vez que interactuamos. 
# Mostrar mensajes previos en la interfaz. 
for msg in st.session_state.mensajes: # Nos intersa saber el tipo de mensaje que estamos guardando. 
    if isinstance(msg, SystemMessage): 
        #No muestro el mensaje por pantalla
        continue
    # SI no es mensaje del sistema, es del modelo o de la persona. 
    role = "assistant" if isinstance(msg,AIMessage) else "user"

    with st.chat_message(role): # Representación del mensaje
        st.markdown(extraer_texto(msg.content))

# Borrar : 
if st.button("🗑️ Nueva conversación"):
    st.session_state.mensajes = []
    st.rerun() # Se reejecuta la interfaz de streamlit

# Cuadro de entrada de texto de usuario.
consulta = st.chat_input("Escribe tu consulta bro: ") # Esto podría 

# Comprobar si hay texto o no.
if consulta:
    # Mostrar y almacenar mensaje del usuario
    with st.chat_message("user"):
        st.markdown(consulta)
    
    # Generar y mostrar respuesta del asistente
    try:
        with st.chat_message("assistant"):
            response_placeholder = st.empty() # Esto añade componenetes que se representan poco a poco.
            full_response = ""

            # Streaming de la respuesta (poco a poco)
            for chunk in cadena.stream({"mensaje": consulta, "historial": st.session_state.mensajes}): # Método stream,
                # le proporcionamos las variables dinamicas. Stream devuelve las generaciones poco a poco, los manda como chuncks
                # Recorremos los chuncks y los vamos concatenando.
                contenido = chunk if isinstance(chunk, str) else chunk.content
                texto_chunk = extraer_texto(contenido)

                full_response += texto_chunk # Acá concatenamos y usamos el contenedor vacío 
                response_placeholder.markdown(full_response + "▌") # el contenedor vacío va mostrando la respuesta.
            
            response_placeholder.markdown(full_response)
        # Alamacenamiento de los mensajes tanto de la consulta como la respuesta dada por el modelo. 
        st.session_state.mensajes.append(HumanMessage(content=consulta))
        st.session_state.mensajes.append(AIMessage(content=full_response))
        
    except Exception as e:
        st.error(f"Error al generar respuesta: {str(e)}")
        
