from utils.env import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser

load_dotenv()
# Templates: dynamic variables that can be substituted at runtime.

# Chain: sequence of steps executed in order.
### Can be sequential chains or graphs.

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash",
    temperature=0.3,
)

template = PromptTemplate(
    input_variables=["nombre"], # Dynamic input variables
    template="""
    Saluda al usuario con su nombre\n
    Nombre del usuario: {nombre}\n Asistente: 
    """
)


# IMPLEMENTING CHAINS WITH | -> LCEL (LangChain Expression Language) chain
chain = template | llm # Chained pipeline.
resultado = chain.invoke({"nombre":"Miguel"})
# print(resultado.content)
print(resultado.text)