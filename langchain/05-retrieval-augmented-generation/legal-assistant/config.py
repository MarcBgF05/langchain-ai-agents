from pathlib import Path

# Configuración de modelos
EMBEDDING_MODEL = "gemini-embedding-001"
QUERY_MODEL = "gemini-3.1-flash-lite" # El que podría filtrar la información que se está recuperando.
GENERATION_MODEL = "gemini-3.5-flash-lite" # La generación final. Modelo más potento.

# Configuración del vector store
CHROMA_DB_PATH = str(Path(__file__).resolve().parent / "persistencia")

# Configuración del retriever
SEARCH_TYPE = "mmr"
MMR_DIVERSITY_LAMBDA = 0.7
MMR_FETCH_K = 20
SEARCH_K = 2

# Configuracion alternativa para retriever hibrido
ENABLE_HYBRID_SEARCH = True
SIMILARITY_THRESHOLD = 0.70