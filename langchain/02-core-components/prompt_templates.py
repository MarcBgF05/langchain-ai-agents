from langchain_core.prompts import PromptTemplate

from utils.env import load_dotenv
load_dotenv()


# System prompt and user prompt.
# For conversational flows, ChatPromptTemplate is preferred.


# Template
template = """ Eres un experto en marketing.
Sugiere un eslogan creativo para un producto {producto}"""

prompt = PromptTemplate(
    template=template,
    input_variables=["producto"] # Input variable expected by the template
)

full_prompt = prompt.format(producto="Café orgánico") # Test template formatting
print(full_prompt)