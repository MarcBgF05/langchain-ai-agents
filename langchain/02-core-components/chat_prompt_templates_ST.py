import streamlit as st
from utils.env import load_env
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
load_env()



# System prompt and user prompt.
# For conversational flows, ChatPromptTemplate lets us pass a list of messages
# corresponding to different roles.

# ChatTemplate
# Initial app configuration.
st.set_page_config(
    page_title="Gemini de Temu",
    page_icon="🤖"
)

st.title("🤖 Gemini de temu")
st.markdown("Este es un **Gemini de temu** crack")

# LangChain model configuration.
chat_model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash",
    temperature=0.5
)


def extraer_texto(contenido):
    """Convert a Gemini/LangChain response into displayable text for Streamlit."""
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

# Memory - persisted across Streamlit reruns via session_state dictionary

# Sidebar for models and temperature:
with st.sidebar:
    st.header("Configuración")
    temperature = st.slider("Temperatura", 0.0, 1.0, 0.5, 0.1)
    model_name = st.selectbox("Modelo", ["gemini-3.6-flash", "gemini-3.5-flash", "gemini-3.5-flash-lite"])

    # Configurable personality.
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
    
    # Recreate the model with updated parameters
    chat_model = ChatGoogleGenerativeAI(model=model_name, temperature=temperature)

    # System messages mapped by personality
    system_messages = {
        "Útil y amigable": "Eres un asistente útil y amigable. Responde de manera clara y concisa" ,
        "Profesional y formal":"Eres un asistente profesional y formal. Proporciona respuestas precisas y bien estructuradas.",
        "Casual y relajado": "Eres un asistente casual y relajado. Habla de forma natural y amigable, como un buen amigo",
        "Experto técnico":"Eres un assistente experto técnico,. Proporciona respuestas detallads con precisión técnica",
        "Creativo y divertido": "Eres un asistente  creativo y divertido. Usa analogías, ejemplois creativos  y mantén un tono alegre"

    }

    # Create the prompt template with specific behavior
    chat_prompt = ChatPromptTemplate.from_messages([
    ("system","Eres un asistente útil y amigable, Responde de manera clara y concisa"),
    # Conversation history and current message - handled as formatted text.
    ("human", "Historial de la conversación:\n{historial}\n\nPregunta actual: {mensaje}")
    ])

    # LCEL chain
    cadena = chat_prompt | chat_model

# Initialize message history
if "mensajes" not in st.session_state:
    st.session_state.mensajes = []

# If messages already exist, Streamlit reruns the script on each interaction.
# Display previous messages in the UI.
for msg in st.session_state.mensajes: # Check the message type stored in history.
    if isinstance(msg, SystemMessage): 
        # Do not display system messages on screen
        continue
    # If not a system message, it belongs to the assistant or user.
    role = "assistant" if isinstance(msg,AIMessage) else "user"

    with st.chat_message(role): # Render message
        st.markdown(extraer_texto(msg.content))

# Clear conversation:
if st.button("🗑️ Nueva conversación"):
    st.session_state.mensajes = []
    st.rerun() # Rerun the Streamlit UI

# User text input box.
consulta = st.chat_input("Escribe tu consulta bro: ") # User query input

# Check if text was entered.
if consulta:
    # Display and store user message
    with st.chat_message("user"):
        st.markdown(consulta)
    
    # Generate and display assistant response
    try:
        with st.chat_message("assistant"):
            response_placeholder = st.empty() # Placeholder container updated incrementally.
            full_response = ""

            # Stream the response incrementally
            for chunk in cadena.stream({"mensaje": consulta, "historial": st.session_state.mensajes}): # Stream method
                # Pass dynamic variables; stream yields response chunks incrementally.
                # Iterate over chunks and concatenate them.
                contenido = chunk if isinstance(chunk, str) else chunk.content
                texto_chunk = extraer_texto(contenido)

                full_response += texto_chunk # Append chunk and update the placeholder container
                response_placeholder.markdown(full_response + "▌") # Show incremental output in the placeholder
            
            response_placeholder.markdown(full_response)
        # Store both the user query and the model response in history.
        st.session_state.mensajes.append(HumanMessage(content=consulta))
        st.session_state.mensajes.append(AIMessage(content=full_response))
        
    except Exception as e:
        st.error(f"Error al generar respuesta: {str(e)}")
        
