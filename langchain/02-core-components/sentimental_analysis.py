from langchain_core.runnables import RunnableLambda, RunnableParallel
from langchain_google_genai import ChatGoogleGenerativeAI
from utils.env import load_dotenv
import json

load_dotenv()
# Model configuration
llm = ChatGoogleGenerativeAI(model="gemini-3.1-flash-lite", temperature=0)

# Helper wrapper for model invocation.
def invoke_model(prompt):
    """Invoke Gemini with automatic function calling disabled (no tools used)."""
    return llm.invoke(prompt, automatic_function_calling={"disable": True})

# 2. Text preprocessor
## Goal: clean and prepare input text.

def preprocess_text(text):
    """Clean text by stripping whitespace and limiting length."""
    return text.strip()[:500]

preprocessor = RunnableLambda(preprocess_text)

# 3. Generate summaries.
def generate_summary(text):
    """Generate a concise summary of the text."""
    prompt = f"Resume en una sola oración {text}" # Prompt placeholder
    response = invoke_model(prompt)
    return response_text(response)


# Add parallel branch.
summary_branch = RunnableLambda(generate_summary)

def response_text(response):
    """Extract text from a response, even when Gemini returns content blocks."""
    content = response.content
    if isinstance(content, str):
        return content

    if isinstance(content, list):
        parts = []
        for block in content:
            if isinstance(block, str):
                parts.append(block)
            elif isinstance(block, dict) and isinstance(block.get("text"), str):
                parts.append(block["text"])
        text = "".join(parts)
        if text:
            return text

    raise TypeError(f"Contenido de respuesta no compatible: {type(content).__name__}")

# 4. Sentiment analyzer.
### Goal: analyze sentiment and return structured JSON.
def analyze_sentiment(text):
    """Analyze sentiment and return a structured result."""
    prompt = f"""
    Analiza el sentimiento del sieguiente texto.
    Responde Únicamente en fomato de JSON válido. 
    {{
        "sentimiento" : "positivo|negativo|neutro", "razon": "justificación breve"
    }}
    Texto {text}
    """
    response = invoke_model(prompt)
    try:
        content = response_text(response).strip()
        if content.startswith("```"):
            content = content.split("\n", 1)[-1].rsplit("```", 1)[0].strip()
        return json.loads(content)
    except (json.JSONDecodeError, TypeError):
        return{
            "sentimiento": "neutro", "razon" : "Error en mi análisis"
        }

# Parallelizing
sentiment_branch = RunnableLambda(analyze_sentiment)

# 5. Merge function.
## Goal: combine summary and sentiment analysis results.

def merge_results(data):
    """Combine both branch results into a unified format."""
    return{
        "resumen": data["resumen"],
        "sentimiento": data["sentimiento_data"]["sentimiento"],
        "razon": data["sentimiento_data"]["razon"]
    }

merger = RunnableLambda(merge_results)

# 6. Función de Procesamiento principal. - Secuencial
# def process_one(t):
#     resumen = generate_summary(t)
#     sentimiento_data = analyze_sentiment(t)
#     return merge_results({
#         "resumen": resumen,
#         "sentimiento_data" : sentimiento_data
#     })


# convertir en runnable
#process = RunnableLambda(process_one)

# 7. Construcción de cadena.
#chain = preprocessor | process

#-----------------------------------------------
parallel_analysis = RunnableParallel({
    "resumen" : summary_branch,
    "sentimiento_data":sentiment_branch
})


# Full chain
chain = preprocessor | parallel_analysis | merge_results


# # 8. Prueba
# texto_prueba = [
#     "Me encanta este producto! Funciona perfectamente y llegó muy rápido",
#     "El servicio al cliente fue terrible, nadie me ayudó con mi problema",
#     "El clima está nublado hoy, probablemente llueva más tarde."

# ]

# for texto in texto_prueba:
#     resultado = chain.invoke(texto)
#     print(f"Texto: {texto}")
#     print(f"Resultado: {resultado}")
#     print("-" *50)


#*********BATCH - Batch processing with LangChain*******************
texto_prueba = [
    "Me encanta este producto! Funciona perfectamente y llegó muy rápido",
    "El servicio al cliente fue terrible, nadie me ayudó con mi problema",
    "El clima está nublado hoy, probablemente llueva más tarde."

]


resultado_batch = chain.batch(texto_prueba)
print(resultado_batch)