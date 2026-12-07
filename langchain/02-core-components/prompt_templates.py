from langchain_core.prompts import PromptTemplate

from utils.env import load_dotenv
load_dotenv()


# Prompt de sistemas y prompt de usuario.
# Al usar conversación, usamos Chatprompttemplate


#Plantilla
template = """ Eres un experto en marketing.
Sugiere un eslogan creativo para un producto {producto}"""

prompt = PromptTemplate(
    template=template,
    input_variables=["producto"] # El valor que queremos que reciba 
)

full_prompt = prompt.format(producto="Café orgánico") # Probamos que tal se comporta
print(full_prompt)