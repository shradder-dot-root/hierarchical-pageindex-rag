# Quick Setup Guide

## Step-by-Step Installation

### 1. Install Ollama

**Linux:**
```bash
curl -fsSL https://ollama.ai/install.sh | sh
```

**macOS:**
```bash
brew install ollama
```

### 2. Pull Llama3 Model
```bash
ollama pull llama3
```

### 3. Start Ollama Server
```bash
ollama serve
```

Keep this terminal open. Ollama must be running for the chatbot to work.

### 4. Install Python Dependencies

Open a new terminal and navigate to the project directory:

```bash
cd "/home/kamalesh-jikamade/Desktop/Python/RAG/Vectorless RAG"
```

Create a virtual environment (recommended):
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

Install dependencies:
```bash
pip install -r requirements.txt
```

### 5. Run the Application

```bash
streamlit run main.py
```

The application will open in your browser at `http://localhost:8501`

## Quick Test

1. Upload a PDF file (any PDF with text)
2. Click "Process PDF" and wait for processing to complete
3. Ask a question like "What is this document about?"
4. View the answer and selected chunks

## Troubleshooting

**"Cannot connect to Ollama"**
- Run `ollama serve` in a separate terminal
- Check: `curl http://localhost:11434/api/tags`

**"No module named 'streamlit'"**
- Activate virtual environment: `source venv/bin/activate`
- Install dependencies: `pip install -r requirements.txt`

**Slow processing**
- This is normal! Summary generation takes 1-2 seconds per chunk
- Large PDFs will take several minutes
- Processed PDFs are cached for faster reloading

## Configuration

Edit `config.py` to customize:
- `CHUNK_SIZE`: Tokens per chunk (default: 400)
- `TOP_K_CHUNKS`: Number of chunks to retrieve (default: 3)
- `MODEL_NAME`: Ollama model to use (default: llama3)

## Project Structure

```
├── main.py           # Streamlit UI
├── config.py         # Configuration
├── llm.py            # Ollama API interface
├── pdf_loader.py     # PDF extraction
├── chunker.py        # Chunking & summarization
├── retriever.py      # Vectorless retrieval
├── requirements.txt  # Dependencies
└── cache/            # Cached PDFs (auto-created)
```

## How It Works

1. **PDF Upload** → Extract text
2. **Chunking** → Split into 400-token chunks
3. **Summarization** → Generate 1-line summary per chunk
4. **Caching** → Save as JSON for reuse
5. **Question** → Show summaries to LLM
6. **Retrieval** → LLM selects top 3 relevant chunks
7. **Answer** → Generate answer from selected chunks

**No embeddings. No vector database. Just LLM reasoning!**
