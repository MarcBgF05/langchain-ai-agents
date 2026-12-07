from utils.env import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser

load_dotenv()
# Templates: Variables dinámicas que se podrán ir sustituyendo en el programa. 

# Chain: Secuencia de pasos que nos permite llevar una secuencia de pasos.
### Pueden ser cadenas secuenciales, grafos. 

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash",
    temperature=0.3,
)

template = PromptTemplate(
    input_variables=["nombre"], # Variables de entrada dinámicanas
    template="""
    Saluda al usuario con su nombre\n
    Nombre del usuario: {nombre}\n Asistente: 
    """
)


# IMPLEMENTACION DE CADENAS CON |  -> Esto es la cadena LCEL
chain = template | llm # Cadena a concatenar. 
resultado = chain.invoke({"nombre":"Miguel"})
# print(resultado.content)
print(resultado.text)