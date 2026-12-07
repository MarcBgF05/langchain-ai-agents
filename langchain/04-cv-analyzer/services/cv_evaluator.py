#from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI
from models.cv_model import AnalisisCV
from prompts.cv_prompts import crear_sistema_prompts

def crear_evaluador_cv():
    modelo_base = ChatGoogleGenerativeAI(
        model="gemini-3-flash-preview",
        temperature = 0.2
    )


    # Añadimos el formato de salida.
    modelo_estructurado = modelo_base.with_structured_output(AnalisisCV) # Modelo con salida estructurada.
    chat_prompt = crear_sistema_prompts()

    # Elaboramos la cadena
    cadena_evaluacion = chat_prompt | modelo_estructurado

    return cadena_evaluacion

def evaluar_candidato(texto_cv: str, descripcion_puesto: str) -> AnalisisCV : # Tipo de salida
    try:
        cadena_evaluacion = crear_evaluador_cv()
        resultado = cadena_evaluacion.invoke(
            {
                "texto_cv" : texto_cv,
                "descripcion_puesto" : descripcion_puesto
            }
        )
        return resultado
    except Exception as e :
        return AnalisisCV(
            nombre_candidato="Error en procesamiento",
            experiencia_años=0,
            habilidades_clave=["Error al procesar CV"],
            education="No se puede determinar.",
            experiencia_relevante="Error durante el análisis.",
            fortalezas=["Requiere revisión manual del CV"],
            areas_mejora=["Verificar formato y legibilidad del PDF"],
            porcentaje_ajuste=0


        )
     

# def crear_evaluador_cv():
#     modelo_base = ChatGoogleGenerativeAI(
#         model="gemini-3-flash-preview",
#         temperature=0.2
#     )

#     modelo_estructurado = modelo_base.with_structured_output(AnalisisCV)
#     chat_prompt = crear_sistema_prompts()
#     cadena_evaluacion = chat_prompt | modelo_estructurado

#     return cadena_evaluacion

# def evaluar_candidato(texto_cv: str, descripcion_puesto: str) -> AnalisisCV:
#     try:
#         cadena_evaluacion = crear_evaluador_cv()

#         resultado = cadena_evaluacion.invoke({
#             "texto_cv": texto_cv,
#             "descripcion_puesto": descripcion_puesto
#         })

#         return resultado
    
#     except Exception as e:
#         return AnalisisCV(
#             nombre_candidato="Error en procesamiento.",
#             experiencia_años=0,
#             habilidades_clave=["Error al procesar CV"],
#             education="No se puede determinar.",
#             experiencia_relevante="Error durante el análisis.",
#             fotalezas=["Requiere revisión manual del CV"],
#             areas_mejora=["Verificar formato y legibilidad del PDF"],
#             porcetaje_ajuste=0
#         )
