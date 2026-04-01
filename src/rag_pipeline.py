from langchain_community.llms import Ollama
from langchain_core.messages import HumanMessage

# Cache LLM instances to avoid recreating them
_llm_cache = {}

def get_ollama_llm(model="llama3", base_url="http://localhost:11434"):
    """Get or create cached Ollama LLM instance."""
    cache_key = f"{model}_{base_url}"
    
    if cache_key not in _llm_cache:
        _llm_cache[cache_key] = Ollama(
            model=model, 
            base_url=base_url,
            temperature=0.3  # More consistent responses
        )
    
    return _llm_cache[cache_key]

def ask_codebase(query, db, model="llama3", base_url="http://localhost:11434", k=5):
    """Query the codebase using RAG with high-quality retrieval.
    
    Args:
        query: The question to ask about the code
        db: The FAISS vector database
        model: The LLM model to use
        base_url: Ollama server URL
        k: Number of code chunks to retrieve (higher for better accuracy on complex queries)
    """
    # Retrieve relevant code chunks with higher k for better context
    # GitHub repos benefit from more context chunks
    docs = db.similarity_search(query, k=k)
    
    if not docs:
        return "No relevant code found for your query."
    
    # Format context with better structure
    context_parts = []
    for i, doc in enumerate(docs, 1):
        content = doc.page_content.strip()
        if content:
            # Add separator between chunks for clarity
            context_parts.append(f"[Code Snippet {i}]\n{content}")
    
    context = "\n\n".join(context_parts)
    
    # Enhanced prompt for better code understanding
    prompt = f"""You are an expert code analyst. Based on the provided code snippets, answer the question accurately.

IMPORTANT:
- Reference specific functions, classes, or variables from the code
- Explain the logic clearly
- If the code doesn't contain the answer, say so
- Provide code examples if relevant

Code Context:
{context}

Question: {query}

Provide a clear, detailed answer based on the code shown."""
    
    # Use cached LLM instance
    llm = get_ollama_llm(model, base_url)
    
    response = llm.invoke(prompt)
    
    return response
