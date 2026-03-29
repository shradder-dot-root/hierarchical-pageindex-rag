import streamlit as st
import json
import hashlib
import os
from datetime import datetime
from pathlib import Path

import config
from pdf_loader import extract_text_from_pdf
from chunker import create_page_index
from retriever import answer_question
from llm import test_ollama_connection

st.set_page_config(
    page_title="Vectorless RAG PDF Chatbot",
    page_icon="📚",
    layout="wide"
)

def get_pdf_hash(pdf_file) -> str:
    pdf_file.seek(0)
    file_hash = hashlib.sha256(pdf_file.read()).hexdigest()
    pdf_file.seek(0)
    return file_hash

def save_to_cache(pdf_hash: str, filename: str, page_index: list):
    cache_file = os.path.join(config.CACHE_DIR, f"{pdf_hash}.json")
    cache_data = {
        "pdf_hash": pdf_hash,
        "filename": filename,
        "processed_date": datetime.now().isoformat(),
        "page_index": page_index
    }
    
    with open(cache_file, 'w') as f:
        json.dump(cache_data, f, indent=2)

def load_from_cache(pdf_hash: str):
    cache_file = os.path.join(config.CACHE_DIR, f"{pdf_hash}.json")
    
    if os.path.exists(cache_file):
        with open(cache_file, 'r') as f:
            return json.load(f)
    return None

def initialize_session_state():
    if 'processed_data' not in st.session_state:
        st.session_state.processed_data = None
    if 'chat_history' not in st.session_state:
        st.session_state.chat_history = []
    if 'current_pdf' not in st.session_state:
        st.session_state.current_pdf = None

def process_pdf(pdf_file):
    pdf_hash = get_pdf_hash(pdf_file)
    
    cached_data = load_from_cache(pdf_hash)
    if cached_data:
        st.success(f"✅ Loaded from cache: {cached_data['filename']}")
        return cached_data['page_index'], cached_data['filename']
    
    temp_pdf_path = os.path.join(config.CACHE_DIR, "temp.pdf")
    with open(temp_pdf_path, 'wb') as f:
        f.write(pdf_file.getbuffer())
    
    with st.spinner("📄 Extracting text from PDF..."):
        pdf_data = extract_text_from_pdf(temp_pdf_path)
    
    if not pdf_data:
        st.error("Failed to extract text from PDF.")
        return None, None
    
    st.info(f"📊 Extracted {pdf_data['extracted_pages']} pages")
    
    progress_bar = st.progress(0)
    status_text = st.empty()
    
    def progress_callback(current, total):
        progress = current / total
        progress_bar.progress(progress)
        status_text.text(f"🔄 Creating PageIndex: {current}/{total} pages")
    
    with st.spinner("📑 Creating PageIndex with summaries..."):
        page_index = create_page_index(pdf_data['pages'], progress_callback)
    
    progress_bar.empty()
    status_text.empty()
    
    save_to_cache(pdf_hash, pdf_file.name, page_index)
    
    os.remove(temp_pdf_path)
    
    st.success(f"✅ Created hierarchical PageIndex tree for {page_index['total_pages']} pages successfully!")
    
    return page_index, pdf_file.name

def main():
    st.title("📚 Vectorless RAG PDF Chatbot")
    st.markdown("*Ask questions about your PDF using LLM-based retrieval (no embeddings!)*")
    
    initialize_session_state()
    
    if not test_ollama_connection():
        st.error("⚠️ Cannot connect to Ollama. Please make sure Ollama is running on http://localhost:11434")
        st.info("Start Ollama with: `ollama serve`")
        return
    
    with st.sidebar:
        st.header("📁 PDF Upload")
        
        uploaded_file = st.file_uploader("Choose a PDF file", type=['pdf'])
        
        if uploaded_file:
            if st.button("🔄 Process PDF", type="primary"):
                page_index, filename = process_pdf(uploaded_file)
                if page_index:
                    st.session_state.processed_data = page_index
                    st.session_state.current_pdf = filename
                    st.session_state.chat_history = []
        
        if st.session_state.current_pdf:
            st.success(f"📄 **Current PDF:** {st.session_state.current_pdf}")
            if isinstance(st.session_state.processed_data, dict) and 'total_pages' in st.session_state.processed_data:
                st.info(f"📊 **Pages:** {st.session_state.processed_data['total_pages']}")
                st.info(f"🌲 **Tree Structure:** Hierarchical PageIndex")
            else:
                st.info(f"📊 **Pages:** {len(st.session_state.processed_data)}")
            
            if st.button("🗑️ Clear Conversation"):
                st.session_state.chat_history = []
                st.rerun()
        
        st.markdown("---")
        st.markdown("### ⚙️ Settings")
        st.markdown(f"**Model:** {config.MODEL_NAME}")
        st.markdown(f"**Approach:** PageIndex (Vectorless RAG)")
        st.markdown(f"**Top-K:** {config.TOP_K_CHUNKS} pages")
        
        with st.expander("📖 How it works"):
            st.markdown("""
            1. **Upload PDF** - Extract text page-by-page
            2. **Build Tree** - Create hierarchical PageIndex structure
            3. **Navigate Tree** - LLM reasons through tree to find relevant sections
            4. **Get Answer** - Generate answer from selected pages
            
            *Hierarchical Tree-based Vectorless RAG - No embeddings or vector databases!*
            """)
    
    if not st.session_state.processed_data:
        st.info("👈 Upload and process a PDF to start chatting!")
        return
    
    st.markdown("### 💬 Chat")
    
    for i, qa in enumerate(st.session_state.chat_history):
        with st.chat_message("user"):
            st.write(qa['question'])
        
        with st.chat_message("assistant"):
            st.write(qa['answer'])
            
            with st.expander(f"📎 View selected pages ({len(qa['selected_page_numbers'])})"):
                for page_num in qa['selected_page_numbers']:
                    if isinstance(st.session_state.processed_data, dict) and 'pages' in st.session_state.processed_data:
                        pages = st.session_state.processed_data['pages']
                    else:
                        pages = st.session_state.processed_data
                    
                    page = next((p for p in pages if p['page_number'] == page_num), None)
                    if page:
                        st.markdown(f"**Page {page_num}:**")
                        st.text_area(f"Content", page['text'], height=100, key=f"page_{i}_{page_num}")
    
    question = st.chat_input("Ask a question about the PDF...")
    
    if question:
        st.session_state.chat_history.append({"question": question, "answer": "...", "selected_page_numbers": []})
        st.rerun()
    
    if st.session_state.chat_history and st.session_state.chat_history[-1]['answer'] == "...":
        with st.spinner("🤔 Thinking..."):
            result = answer_question(
                st.session_state.chat_history[-1]['question'],
                st.session_state.processed_data
            )
            
            st.session_state.chat_history[-1] = {
                "question": result['question'],
                "answer": result['answer'],
                "selected_page_numbers": result['selected_page_numbers']
            }
            st.rerun()

if __name__ == "__main__":
    main()
