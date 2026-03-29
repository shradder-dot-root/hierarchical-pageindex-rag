# � Hierarchical PageIndex - Vectorless RAG Chatbot

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.31.0-FF4B4B.svg)](https://streamlit.io)

A complete implementation of **hierarchical tree-based Vectorless RAG** (Retrieval-Augmented Generation) using Ollama. This project demonstrates an innovative approach to RAG inspired by [VectifyAI/PageIndex](https://github.com/VectifyAI/PageIndex) that eliminates the need for embeddings and vector databases, using LLM reasoning and tree navigation for retrieval instead.

## 🌟 Key Features

- **🌲 Hierarchical Tree Structure** - Builds table-of-contents-like tree index from PDFs
- **🧠 LLM-Based Reasoning** - Uses LLM to navigate tree and select relevant sections
- **❌ No Embeddings Required** - No embedding models or vector representations
- **❌ No Vector Database** - Stores data as hierarchical JSON structure
- **🔒 Local & Private** - Runs entirely on your machine with Ollama
- **💡 Explainable Retrieval** - Clear reasoning path through tree structure
- **⚡ Caching System** - Processed PDFs are cached for faster reloading
- **🎨 Clean UI** - Simple Streamlit interface for easy interaction

## 🏗️ Architecture

### Hierarchical PageIndex Approach

```
PDF → Extract Pages → Build Tree Structure (with summaries)
                            ↓
User Question → Navigate Tree (LLM reasoning at each level)
                            ↓
              Select Relevant Nodes → Get Pages → Generate Answer
```

### Workflow

1. **Upload PDF** - Extract text page-by-page from PDF
2. **Build Tree** - Create hierarchical PageIndex structure with:
   - Document title (LLM-generated)
   - Section nodes with titles and summaries
   - Multi-level tree organization (max 3 levels)
3. **Store as JSON** - Cache tree structure (no vector database)
4. **Navigate Tree** - LLM reasons through tree levels to find relevant sections
5. **Retrieve Pages** - Extract pages from selected nodes
6. **Generate Answer** - LLM answers based on retrieved page content

### Tree Structure Example

```json
{
  "title": "Financial Report 2023",
  "node_id": "0000",
  "start_index": 0,
  "end_index": 50,
  "summary": "Annual financial report...",
  "nodes": [
    {
      "title": "Revenue Analysis",
      "node_id": "0000000",
      "start_index": 0,
      "end_index": 15,
      "summary": "Quarterly revenue breakdown...",
      "nodes": []
    }
  ]
}
```

## 📋 Prerequisites

### 1. Install Ollama

Download and install Ollama from [https://ollama.ai](https://ollama.ai)

**Linux:**
```bash
curl -fsSL https://ollama.ai/install.sh | sh
```

**macOS:**
```bash
brew install ollama
```

### 2. Pull a Model

**Recommended for low-RAM systems (< 2GB available):**
```bash
ollama pull tinyllama
```

**For better performance (requires 4GB+ RAM):**
```bash
ollama pull llama3.2:1b
```

**For best results (requires 8GB+ RAM):**
```bash
ollama pull llama3
```

### 3. Start Ollama Server

```bash
ollama serve
```

The server should be running on `http://localhost:11434`

## 🚀 Installation

### 1. Clone or Download this Repository

```bash
cd "Vectorless RAG"
```

### 2. Create Virtual Environment (Recommended)

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

## ▶️ Running the Application

### 1. Make Sure Ollama is Running

```bash
ollama serve
```

### 2. Start the Streamlit App

```bash
streamlit run main.py
```

### 3. Open Your Browser

The app should automatically open at `http://localhost:8501`

## 📖 How to Use

1. **Upload PDF** - Click "Choose a PDF file" in the sidebar
2. **Process PDF** - Click "Process PDF" button (this may take a few minutes)
3. **Ask Questions** - Type your question in the chat input
4. **View Results** - See the answer and expand to view selected chunks

## 🗂️ Project Structure

```
Vectorless RAG/
├── main.py              # Streamlit UI application
├── pdf_loader.py        # PDF text extraction (page-by-page)
├── chunker.py           # Hierarchical tree builder with PageIndex
├── retriever.py         # Tree navigation and answer generation
├── llm.py               # Ollama API interface
├── config.py            # Configuration settings
├── requirements.txt     # Python dependencies
├── README.md            # This file
├── SETUP_GUIDE.md       # Detailed setup instructions
├── LICENSE              # MIT License
├── .gitignore           # Git ignore rules
└── cache/               # Cached tree structures (auto-created)
```

## ⚙️ Configuration

Edit `config.py` to customize settings:

```python
OLLAMA_API_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "tinyllama"  # or "llama3.2:1b", "llama3"
TOP_K_CHUNKS = 3          # Number of pages to retrieve
REQUEST_TIMEOUT = 120     # API timeout in seconds

# Tree structure parameters
MAX_PAGES_PER_NODE = 10   # Max pages before splitting into children
MAX_TOKENS_PER_NODE = 20000  # Max tokens per node
TREE_MAX_DEPTH = 3        # Maximum tree depth
```

## 🔧 Troubleshooting

### "Cannot connect to Ollama"
- Make sure Ollama is running: `ollama serve`
- Check if the server is accessible: `curl http://localhost:11434/api/tags`
- Verify the model is installed: `ollama list`

### "Failed to extract text from PDF"
- Ensure the PDF is not encrypted
- Try a different PDF file
- Check if the PDF contains actual text (not just images)

### Slow Processing
- Summary generation takes time (1-2 seconds per chunk)
- Large PDFs will take longer to process
- Processed PDFs are cached for faster reloading

### Poor Answer Quality
- Try increasing `TOP_K_CHUNKS` in `config.py`
- Use more specific questions
- Ensure the answer is actually in the PDF

## 🎯 How It Works

### Traditional RAG vs Hierarchical PageIndex

| Approach | Traditional Vector RAG | Hierarchical PageIndex (This Project) |
|----------|----------------------|---------------------------------------|
| **Indexing** | Text → Embeddings → Vector DB | Text → Tree Structure → JSON |
| **Retrieval** | Semantic similarity search | LLM reasoning through tree |
| **Selection** | Cosine distance (similarity) | Multi-level reasoning (relevance) |
| **Explainability** | Black box | Clear tree navigation path |
| **Infrastructure** | Requires vector DB | Simple JSON files |

### Advantages

- ✅ **Reasoning over Similarity** - LLM understands context and relationships
- ✅ **Hierarchical Navigation** - Mimics human document navigation
- ✅ **Explainable** - Clear path through tree structure
- ✅ **No Embeddings** - No embedding models or vector databases needed
- ✅ **Structure-Aware** - Preserves document organization
- ✅ **Cost-effective** - Fully local with Ollama
- ✅ **Privacy** - All processing happens locally

### Trade-offs

- ⚠️ **Processing Time** - Tree building requires multiple LLM calls
- ⚠️ **LLM Dependent** - Quality depends on model's reasoning ability
- ⚠️ **Not Real-time** - Initial processing takes time (cached afterwards)

## 🎯 Use Cases

This approach excels at:

- 📊 **Financial Reports** - Navigate complex annual reports and filings
- 📜 **Legal Documents** - Analyze contracts and regulatory documents
- 🏥 **Medical Records** - Review clinical notes and research papers
- 📚 **Academic Papers** - Extract information from research documents
- 🏢 **Corporate Policies** - Query internal documentation
- 📖 **Technical Manuals** - Navigate structured documentation

## 🚀 Future Enhancements

- [ ] Multi-PDF support (query across multiple documents)
- [ ] Conversation memory (use chat history in context)
- [ ] Export tree structure visualization
- [ ] Custom prompt templates
- [ ] Tree structure visualization in UI
- [ ] Support for other LLM providers (OpenAI, Anthropic)
- [ ] Batch processing for multiple PDFs
- [ ] Table of contents extraction from PDFs
- [ ] OCR support for scanned documents

## 📝 Example Questions

After uploading a PDF, try questions like:

- "What is the main topic of this document?"
- "Summarize the key findings"
- "What does the author say about [specific topic]?"
- "List the main conclusions"

## 🛠️ Tech Stack

- **Python 3.8+**
- **Streamlit** - Web UI framework
- **pypdf** - PDF text extraction
- **Ollama** - Local LLM inference
- **TinyLlama / Llama3** - Language models
- **Requests** - HTTP client for Ollama API

## � Acknowledgments

This project is inspired by:
- [VectifyAI/PageIndex](https://github.com/VectifyAI/PageIndex) - Original PageIndex framework
- [Ollama](https://ollama.ai) - Local LLM inference

## 📚 Learn More

- [PageIndex Blog Post](https://vectify.ai/pageindex)
- [Vectorless RAG Explained](https://pageindex.ai/blog)
- [Ollama Documentation](https://github.com/ollama/ollama)

## 📄 License

MIT License - see LICENSE file for details.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📧 Support

If you encounter issues:
1. Check the troubleshooting section
2. Verify Ollama is running properly
3. Ensure all dependencies are installed
4. Check the terminal for error messages

---

**Built with ❤️ using Vectorless RAG**
