from langchain_text_splitters import RecursiveCharacterTextSplitter

def chunk_code(code_docs):
    """Split code documents into meaningful chunks that preserve function/class context."""
    chunks = []
    
    # Use larger chunk size for code to preserve function/class context
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,     # Larger chunks to keep functions/classes intact
        chunk_overlap=200,   # More overlap for better context continuity
        # Prioritize code structure: functions and classes before generic breaks
        separators=[
            "\n\nclass ",      # Class definitions
            "\n\ndef ",        # Main function definitions
            "\n    def ",       # Method definitions (with indentation)
            "\n\nasync def ",  # Async functions
            "\n\n",            # Double newlines
            "\n",              # Single newlines
            " ",               # Words
            ""
        ]
    )
    
    for doc in code_docs:
        doc = doc.strip()
        
        # Skip empty documents
        if not doc:
            continue
        
        # Split each document into chunks
        split_chunks = splitter.split_text(doc)
        chunks.extend(split_chunks)
    
    # Filter chunks: remove very small ones but keep code fragments
    chunks = [c.strip() for c in chunks if len(c.strip()) > 100]
    
    return chunks
