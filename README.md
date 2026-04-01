# Codebase RAG Assistant with Llama

A Retrieval Augmented Generation (RAG) assistant for analyzing and querying codebases using Llama language model and FAISS vector database.

## Features

- 🤖 **Codebase Analysis**: Load and analyze GitHub repositories or local codebases
- 🔍 **Semantic Search**: Find relevant code snippets using embeddings
- 💬 **AI-Powered Q&A**: Ask questions about your codebase and get intelligent answers
- 🚀 **Streamlit UI**: Interactive web interface for easy exploration
- 🦙 **Llama Integration**: Uses Ollama for local LLM inference
- 📦 **FAISS Vector DB**: Efficient similarity search over code embeddings

## Architecture

```
app.py                  # Main Streamlit application
src/
├── loader.py          # Load repositories and code files
├── chunker.py         # Code chunking strategy
├── embeddings.py      # Embedding model loading
├── github_loader.py   # GitHub repository handling
├── vectordb.py        # FAISS vector database operations
└── rag_pipeline.py    # RAG pipeline orchestration
data/
├── repo/              # Local code samples
vector_index.faiss/    # Cached vector indices
```

## Prerequisites

- Python 3.8+
- [Ollama](https://ollama.ai/) installed and running
- Git (for cloning repositories)

## Installation

1. Clone this repository:
```bash
git clone https://github.com/yourusername/codebase-rag-assistant.git
cd codebase-rag-assistant
```

2. Create and activate virtual environment:
```bash
python -m venv venv
# On Windows
venv\Scripts\activate
# On macOS/Linux
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Ensure Ollama is running:
```bash
ollama serve
```

## Usage

Start the Streamlit app:
```bash
streamlit run app.py
```

The app will open at `http://localhost:8501`

### Workflow

1. **Load Repository**: Provide a GitHub URL or select from cached repos
2. **Configuration**: Set Ollama model and URL
3. **Ask Questions**: Query your codebase naturally in the chat interface
4. **View Results**: See relevant code snippets and AI-generated answers

## Configuration

### Environment Variables
- `OLLAMA_MODEL`: Default Llama model to use (default: `llama3`)
- `OLLAMA_URL`: Ollama API endpoint (default: `http://localhost:11434`)

### Supported Models
- `llama3` (recommended)
- `llama2`
- Other models available through Ollama

## Development

### Project Structure
- **Loaders**: Handle repository and document loading
- **Chunker**: Split code into manageable chunks for embeddings
- **Embeddings**: Generate vector representations of code
- **Vector DB**: Store and retrieve embeddings efficiently
- **RAG Pipeline**: Orchestrate retrieval and generation

## Requirements

See `requirements.txt` for package dependencies

## License

MIT License - feel free to use this project for your own purposes

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Author

Ishita Shivhare
