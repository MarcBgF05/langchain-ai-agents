from langchain_core.runnables import RunnableLambda, RunnableParallel
from langchain_google_genai import ChatGoogleGenerativeAI
from utils.env import load_dotenv
import json

load_dotenv()
# configuración del modelo
llm = ChatGoogleGenerativeAI(model="gemini-3.1-flash-lite", temperature=0)

# Un extra - Luego abundo en ello. 
def invoke_model(prompt):
    """Invoca Gemini sin automatic function calling: este flujo no usa tools."""
    return llm.invoke(prompt, automatic_function_calling={"disable": True})

# 2. Preprocesador de texto
## Objetivo. Función que limpta y prepare el texto. 

def preprocess_text(text):
    "Limpiar el texto eliminando espacios y limitando longitud"
    return text.strip()[:500]

preprocessor = RunnableLambda(preprocess_text)

# 3. Generamos Resumenes.
def generate_summary(text):
    """genera un resu,men consido del texto"""
    prompt = f"Resume en una sola oración {text}" # Mejorar prompt
    response = invoke_model(prompt)
    return response_text(response)


# Agregando paralelismo. 
summary_branch = RunnableLambda(generate_summary)

def response_text(response):
    """Extrae texto de una respuesta, incluso si Gemini la devuelve por bloques."""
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

# 4. Analizador de sentimientos.
### El objetivo es analizar el sentimiento y devolver un JSON estructucado.
def analyze_sentiment(text):
    """Anañliza el sentimiento y devuelve resultado estructurado"""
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

# Paralelizando
sentiment_branch = RunnableLambda(analyze_sentiment)

# 5. Función de combinación.
## El objetivo es unificar los resultados de resument y análisis de sentimientos.

def merge_results(data):
    """Combia los resultados de ambas ramas en un formato unificado"""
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


# Cadena completa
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


#*********BATCH- Procesamiento por lotes con LangChain.*******************
texto_prueba = [
    "Me encanta este producto! Funciona perfectamente y llegó muy rápido",
    "El servicio al cliente fue terrible, nadie me ayudó con mi problema",
    "El clima está nublado hoy, probablemente llueva más tarde."

]


resultado_batch = chain.batch(texto_prueba)
print(resultado_batch)