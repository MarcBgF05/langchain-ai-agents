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

@st.cache_resource # Cache resource across Streamlit reruns.
def initializa_rag_system():
    # Load the persisted Chroma vector store.
    vector_store = Chroma(
        embedding_function=GoogleGenerativeAIEmbeddings(model=EMBEDDING_MODEL),
        persist_directory=CHROMA_DB_PATH
    )

    # Models.
    llm_queries = ChatGoogleGenerativeAI(model=QUERY_MODEL, temperature=0)
    llm_generation = ChatGoogleGenerativeAI(model=GENERATION_MODEL, temperature=0.3)

    # Retriever - Retrieve documents using MMR (Maximal Margin Relevance)
    base_retriever = vector_store.as_retriever(
        search_type =SEARCH_TYPE,
        search_kwargs={
            "k" : SEARCH_K,
            "lambda_mult" : MMR_DIVERSITY_LAMBDA,
            "fetch_k" : MMR_FETCH_K
        }
    )

    # Additional similarity retriever for comparison
    similarity_retriever = vector_store.as_retriever(
        search_type="similarity",
        sear_kwargs={"K":SEARCH_K}
    )


    # Prompt template definitions.
    ## Custom prompt for MultiQueryRetriever.
    multi_query_prompt = PromptTemplate.from_template(MULTI_QUERY_PROMPT)

    # MultiQueryRetriever with custom prompt
    mmr_multi_retriever = MultiQueryRetriever.from_llm(
        retriever = base_retriever,
        llm=llm_queries,
        prompt=multi_query_prompt 
    )

    # Ensemble retriever combining MMR and similarity search
    if ENABLE_HYBRID_SEARCH: 
        ensemble_retriever = EnsembleRetriever(
            retrievers=[mmr_multi_retriever,similarity_retriever],
            weights=[0.7,0.3], # Higher weight for MMR
            similarity_threshold=SIMILARITY_THRESHOLD # Filter out documents below this similarity threshold.
        )
        final_retriever = ensemble_retriever
    else:
        final_retriever = mmr_multi_retriever

    # System prompt
    prompt = PromptTemplate.from_template(RAG_TEMPLATE)

    

    ### Helper to format retrieved documents
    def format_docs(docs): # Formats documents returned by the retriever
        formatted = []

        for i, doc in enumerate(docs,1):
            header = f"[Fragmento {i}]"
            if doc.metadata:
                if 'source' in doc.metadata:
                    source = doc.metadata['source'].split("\\")[-1] if '\\' in doc.metadata['source'] else doc.metadata['source']   # Extract filename for cleaner citations.
                    header += f"- Fuente: {source}"
                if 'page' in doc.metadata:
                    header += f" -Página: {doc.metadata['page']}"

            content = doc.page_content.strip()
            formatted.append(f'{header}\n{content}')
        return "\n\n".join(formatted)

    # Chain.
    ## Format retrieved chunks before injecting them into the final prompt.
    ## Base chain: prompt | llm_generation | StrOutputParser()
    rag_chain = (
        {
            "context" : final_retriever | format_docs,
            "question" : RunnablePassthrough() # Passed at invoke time.
        } 
        | prompt 
        | llm_generation
        | StrOutputParser()
    )

    return rag_chain, mmr_multi_retriever


# RAG queries.
def query_rag(question):
    try:
        rag_chain, retriever = initializa_rag_system()

        # Get response
        response = rag_chain.invoke(question)

        # Fetch retrieved documents for display.
        docs = retriever.invoke(question) # Uses invoke instead of deprecated get_relevant_documents

        # Format retrieved documents for the UI.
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
    """Return retriever configuration details."""
    return {
        "tipo": f"{SEARCH_TYPE.upper()} + MultiQuery" + (" + Hybrid" if ENABLE_HYBRID_SEARCH else ""),
        "documentos": SEARCH_K,
        "diversidad": MMR_DIVERSITY_LAMBDA,
        "candidatos": MMR_FETCH_K,
        "umbral": SIMILARITY_THRESHOLD if ENABLE_HYBRID_SEARCH else "N/A"
    }

