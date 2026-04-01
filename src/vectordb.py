from langchain_community.vectorstores import FAISS
import os

VECTOR_DB_PATH = "vector_index.faiss"
VECTOR_DB_METADATA_PATH = "vector_index_metadata.json"

def create_vector_db(chunks, embeddings, use_cache=True):
    """Create or load FAISS vector database with persistence to avoid rebuilding."""
    if not chunks:
        raise ValueError("No chunks provided to create vector database")
    
    # Try to load cached index
    if use_cache and os.path.exists(VECTOR_DB_PATH):
        try:
            db = FAISS.load_local(VECTOR_DB_PATH, embeddings, allow_dangerous_deserialization=True)
            print(f"Loaded cached vector database from {VECTOR_DB_PATH}")
            return db
        except Exception as e:
            print(f"Could not load cached index: {e}. Rebuilding...")
    
    # Verify chunks have content
    non_empty_chunks = [c for c in chunks if c.strip()]
    if not non_empty_chunks:
        raise ValueError("All chunks are empty")
    
    try:
        # Create FAISS index with optimized parameters
        db = FAISS.from_texts(non_empty_chunks, embeddings, metadatas=[{"chunk": i} for i in range(len(non_empty_chunks))])
        
        # Save index for future use
        try:
            db.save_local(VECTOR_DB_PATH)
            print(f"Saved vector database to {VECTOR_DB_PATH}")
        except Exception as save_err:
            print(f"Warning: Could not save index: {save_err}")
        
        return db
    except Exception as e:
        print(f"Error creating FAISS index: {e}")
        raise

def load_vector_db(embeddings):
    """Load existing vector database from disk."""
    if not os.path.exists(VECTOR_DB_PATH):
        return None
    
    try:
        db = FAISS.load_local(VECTOR_DB_PATH, embeddings, allow_dangerous_deserialization=True)
        return db
    except Exception as e:
        print(f"Error loading vector database: {e}")
        return None

