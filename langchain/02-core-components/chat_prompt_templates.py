from langchain_core.prompts import PromptTemplate, ChatPromptTemplate

from utils.env import load_dotenv
load_dotenv()


# System prompt and user prompt.
# For conversational flows, ChatPromptTemplate lets us pass a list of messages
# corresponding to different roles.


chat_prompt_template = ChatPromptTemplate.from_messages([
    ("system", "Eres un treaductor del español al inglés muy preciso"),
    ("human", "{texto}")
])

messages = chat_prompt_template.format_messages(texto = "Hola mundo, ¿cómo estás?")

for m in messages:
    print(f"{type(m)}: {m.content}")