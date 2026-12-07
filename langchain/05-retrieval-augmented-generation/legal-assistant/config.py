from pathlib import Path

# Model configuration
EMBEDDING_MODEL = "gemini-embedding-001"
QUERY_MODEL = "gemini-3.1-flash-lite" # Lightweight model for query generation/filtering.
GENERATION_MODEL = "gemini-3.5-flash-lite" # Final response generation model.

# Vector store configuration
CHROMA_DB_PATH = str(Path(__file__).resolve().parent / "persistencia")

# Retriever configuration
SEARCH_TYPE = "mmr"
MMR_DIVERSITY_LAMBDA = 0.7
MMR_FETCH_K = 20
SEARCH_K = 2

# Alternative configuration for hybrid retriever
ENABLE_HYBRID_SEARCH = True
SIMILARITY_THRESHOLD = 0.70