from langchain_community.embeddings import HuggingFaceEmbeddings

# Cache embeddings model to avoid reloading
_embeddings_cache = None

def load_embeddings():
    """Load code-optimized embeddings with caching.
    
    Uses a model trained on both code and natural language for better understanding
    of programming concepts.
    """
    global _embeddings_cache
    
    if _embeddings_cache is not None:
        return _embeddings_cache
    
    try:
       
        # multi-qa-MiniLM-L6-cos-v1 is trained on question-answer pairs which works well for code Q&A
        embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/multi-qa-MiniLM-L6-cos-v1",
            model_kwargs={"device": "cpu"},
            encode_kwargs={
                "normalize_embeddings": True,
                "batch_size": 32
            }
        )
        _embeddings_cache = embeddings
        print("Loaded code-optimized embeddings model")
        return embeddings
    except Exception as e:
        print(f"Error loading primary embeddings model: {e}")
        # Fallback to smaller model if primary fails
        #all-MiniLM-L6-v2 is good for semantic search,not necessarily qa
        try:
            print("Falling back to all-MiniLM-L6-v2...")
            embeddings = HuggingFaceEmbeddings(
                model_name="sentence-transformers/all-MiniLM-L6-v2",
                model_kwargs={"device": "cpu"},
                encode_kwargs={"normalize_embeddings": True, "batch_size": 32}
            )
            _embeddings_cache = embeddings
            return embeddings
        except Exception as e2:
            print(f"Error loading fallback embeddings: {e2}")
            raise
