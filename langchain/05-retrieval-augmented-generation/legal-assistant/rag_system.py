from langchain_chroma import Chroma
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from langchain_classic.prompts import PromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from langchain_classic.retrievers.multi_query import MultiQueryRetriever
from langchain_classic.retrievers import EnsembleRetriever
import streamlit as st

from config import *
from prompts import *

@st.cache_resource # Almacenamiento en caché. 
def initializa_rag_system():
    # Primero se debe traer,
    # Vector store - Básicamente se toma de donde viene la data.
    vector_store = Chroma(
        embedding_function=GoogleGenerativeAIEmbeddings(model=EMBEDDING_MODEL),
        persist_directory=CHROMA_DB_PATH
    )

    # Modelos.
    llm_queries = ChatGoogleGenerativeAI(model=QUERY_MODEL, temperature=0)
    llm_generation = ChatGoogleGenerativeAI(model=GENERATION_MODEL, temperature=0.3)

    # Retriever - Recuperar información en base a estrategias como MMR (Maximal Margin Relevance > Similitud de coceno)
    base_retriever = vector_store.as_retriever(
        search_type =SEARCH_TYPE,
        search_kwargs={
            "k" : SEARCH_K,
            "lambda_mult" : MMR_DIVERSITY_LAMBDA,
            "fetch_k" : MMR_FETCH_K
        }
    )

    # Retriver adicional con similarity para comparar
    similarity_retriever = vector_store.as_retriever(
        search_type="similarity",
        sear_kwargs={"K":SEARCH_K}
    )


    # Definición de plantillas de los prompts.
    ## Prompt personalizado para MultiqueryRetriever.
    multi_query_prompt = PromptTemplate.from_template(MULTI_QUERY_PROMPT)

    # Multiqueryretriever con prompt personalizado
    mmr_multi_retriever = MultiQueryRetriever.from_llm(
        retriever = base_retriever,
        llm=llm_queries,
        prompt=multi_query_prompt 
    )

    # Ensemble Retriever que combina mmr y similarity
    if ENABLE_HYBRID_SEARCH: 
        ensemble_retriever = EnsembleRetriever(
            retrievers=[mmr_multi_retriever,similarity_retriever],
            weights=[0.7,0.3], # Mayor peso a MMR
            similarity_threshold=SIMILARITY_THRESHOLD # Al calcular la similitud, el umbral le decimos que no devuelva el documento
            # Si la similitud es inferiro a lo que tiene el umbral.
        )
        final_retriever = ensemble_retriever
    else:
        final_retriever = mmr_multi_retriever

    # System prompt
    prompt = PromptTemplate.from_template(RAG_TEMPLATE)

    

    ### Función para formatear y preprocesar los documentos recuperados
    def format_docs(docs): # Se le debe proporcionar post ejecutar el mmr_multi_retriever
        formatted = []

        for i, doc in enumerate(docs,1):
            header = f"[Fragmento {i}]"
            if doc.metadata:
                if 'source' in doc.metadata:
                    source = doc.metadata['source'].split("\\")[-1] if '\\' in doc.metadata['source'] else doc.metadata['source']   # Mejorar la relación entre fragmentos.
                    header += f"- Fuente: {source}"
                if 'page' in doc.metadata:
                    header += f" -Página: {doc.metadata['page']}"

            content = doc.page_content.strip()
            formatted.append(f'{header}\n{content}')
        return "\n\n".join(formatted)

    # Cadena. 
    ## Preprocesamiento - preprocesar fragmentos de los retrievers antes de incorporarlos en el prompt final.
    ### Algunos no serán relevantes, habrán duplicados, por lo que es necesario limpiar la data.
    ## Cadena base prompt | llm_generation | STRoutputparser()
    rag_chain = (
        {
            "context" : final_retriever | format_docs,
            "question" : RunnablePassthrough() # Esto se lo pasamos más adelante, al momento de invocar la cadena. 
        } 
        | prompt 
        | llm_generation
        | StrOutputParser()
    )

    return rag_chain, mmr_multi_retriever


# Consultas RAG.
def query_rag(question):
    try:
        rag_chain, retriever = initializa_rag_system()

        # Obtener resupuesta
        response = rag_chain.invoke(question)

        # Obtener los documentos para mostrarlos.
        docs = retriever.invoke(question) # Se reemplarazá get_relevant_documents por invoke

        # formatear los docukmentos para mostar.
        docs_info = []
        for i, doc in enumerate(docs[:SEARCH_K], 1):
            doc_info = {
                "fragmento": i,
                "contenido": doc.page_content[:1000] + "..." if len(doc.page_content) > 1000 else doc.page_content,
                "fuente": doc.metadata.get('source', 'No especificada').split("\\")[-1],
                "pagina": doc.metadata.get('page', 'No especificada')
            }
            docs_info.append(doc_info)

        return response, docs_info
    except Exception as e:
        error_msg = f"Error al procesar la cosulta: {str(e)}"
        return error_msg, []


def get_retriever_info():
    """Obtiene información sobre la configuración del retriever"""
    return {
        "tipo": f"{SEARCH_TYPE.upper()} + MultiQuery" + (" + Hybrid" if ENABLE_HYBRID_SEARCH else ""),
        "documentos": SEARCH_K,
        "diversidad": MMR_DIVERSITY_LAMBDA,
        "candidatos": MMR_FETCH_K,
        "umbral": SIMILARITY_THRESHOLD if ENABLE_HYBRID_SEARCH else "N/A"
    }

