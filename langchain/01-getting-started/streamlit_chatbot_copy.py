import streamlit as st
from langchain_openai import ChatOpenAI
#from langchain.schema import AIMessage, HumanMessage, SystemMessage
from langchain_core.messages import SystemMessage, HumanMessage
from langchain_core.messages import AIMessage
from langchain_core.prompts import PromptTemplate

# Initial configuration
st.set_page_config(page_title="Chatbot Básico", page_icon="🤖")
st.title("🤖 Chatbot Básico con LangChain")
st.markdown("Este es un *chatbot de ejemplo* construido con LangChain + Streamlit. ¡Escribe tu mensaje abajo para comenzar!")

with st.sidebar:
    st.header("Configuración")
    temperature = st.slider("Temperatura", 0.0, 1.0, 0.5, 0.1)
    model_name = st.selectbox("Modelo", ["gpt-3.5-turbo", "gpt-4", "gpt-4o-mini"])
    
    # Recreate the model with updated parameters
    chat_model = ChatOpenAI(model=model_name, temperature=temperature)

# Initialize message history in session_state
if "mensajes" not in st.session_state:
    st.session_state.mensajes = []

# Create the prompt template with specific behavior
prompt_template = PromptTemplate(
    input_variables=["mensaje", "historial"],
    template="""Eres un asistente útil y amigable llamado ChatBot Pro. 

Historial de conversación:
{historial}

Responde de manera clara y concisa a la siguiente pregunta: {mensaje}"""
)

# Build chain using LCEL (LangChain Expression Language)
cadena = prompt_template | chat_model

# Render existing conversation history
for msg in st.session_state.mensajes:
    if isinstance(msg, SystemMessage):
        continue  # do not display system messages to the user
    
    role = "assistant" if isinstance(msg, AIMessage) else "user"
    with st.chat_message(role):
        st.markdown(msg.content)

if st.button("🗑️ Nueva conversación"):
    st.session_state.mensajes = []
    st.rerun()

# User input
pregunta = st.chat_input("Escribe tu mensaje:")

if pregunta:
    # Display and store user message
    with st.chat_message("user"):
        st.markdown(pregunta)
    
    # Generate and display assistant response
    try:
        with st.chat_message("assistant"):
            response_placeholder = st.empty()
            full_response = ""

            # Stream the response
            for chunk in cadena.stream({"mensaje": pregunta, "historial": st.session_state.mensajes}):
                full_response += chunk.content
                response_placeholder.markdown(full_response + "▌")
            
            response_placeholder.markdown(full_response)
        
        st.session_state.mensajes.append(HumanMessage(content=pregunta))
        st.session_state.mensajes.append(AIMessage(content=full_response))
        
    except Exception as e:
        st.error(f"Error al generar respuesta: {str(e)}")
        st.info("Verifica que tu API Key de OpenAI esté configurada correctamente.")