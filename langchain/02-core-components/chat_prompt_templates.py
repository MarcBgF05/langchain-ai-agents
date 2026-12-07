from langchain_core.prompts import PromptTemplate, ChatPromptTemplate

from utils.env import load_dotenv
load_dotenv()


# Prompt de sistemas y prompt de usuario.
# Al usar conversación, usamos Chatprompttemplate, nos permite tener una lista
# de mensajes que se corresponderán en distintos roles. 


chat_prompt_template = ChatPromptTemplate.from_messages([
    ("system", "Eres un treaductor del español al inglés muy preciso"),
    ("human", "{texto}")
])

messages = chat_prompt_template.format_messages(texto = "Hola mundo, ¿cómo estás?")

for m in messages:
    print(f"{type(m)}: {m.content}")