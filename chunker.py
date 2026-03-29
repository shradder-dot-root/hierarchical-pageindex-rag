from typing import List, Dict, Optional
from llm import call_ollama
import config
import re

def extract_headings_from_page(text: str) -> List[str]:
    headings = []
    lines = text.split('\n')
    for line in lines[:20]:
        line = line.strip()
        if line and (line.isupper() or len(line.split()) <= 10):
            if not line.endswith('.'):
                headings.append(line)
    return headings[:3]

def generate_node_title(pages: List[Dict[str, any]], start_idx: int, end_idx: int) -> str:
    first_page = pages[start_idx]
    headings = extract_headings_from_page(first_page['text'])
    
    if headings:
        return headings[0]
    
    text_preview = first_page['text'][:500]
    prompt = f"Generate a short, descriptive title (max 8 words) for this section:\n\n{text_preview}"
    
    title = call_ollama(prompt)
    if title:
        title = title.strip().strip('"').strip("'")
        return title[:100]
    
    return f"Section {start_idx+1}-{end_idx+1}"

def generate_node_summary(pages: List[Dict[str, any]], start_idx: int, end_idx: int) -> str:
    combined_text = ""
    for i in range(start_idx, min(end_idx + 1, len(pages))):
        combined_text += pages[i]['text'][:1000] + "\n"
    
    combined_text = combined_text[:3000]
    
    prompt = f"Summarize the main topics and key points of this section in 2-3 sentences:\n\n{combined_text}"
    
    summary = call_ollama(prompt)
    if summary:
        return summary.strip()
    
    return "Summary generation failed."

def build_tree_node(pages: List[Dict[str, any]], start_idx: int, end_idx: int, 
                   node_id: str, depth: int, progress_callback=None) -> Dict[str, any]:
    if progress_callback:
        progress_callback(end_idx + 1, len(pages))
    
    num_pages = end_idx - start_idx + 1
    
    title = generate_node_title(pages, start_idx, end_idx)
    summary = generate_node_summary(pages, start_idx, end_idx)
    
    node = {
        "title": title,
        "node_id": node_id,
        "start_index": start_idx,
        "end_index": end_idx,
        "summary": summary,
        "nodes": []
    }
    
    if num_pages > config.MAX_PAGES_PER_NODE and depth < config.TREE_MAX_DEPTH:
        num_children = min(3, (num_pages + config.MAX_PAGES_PER_NODE - 1) // config.MAX_PAGES_PER_NODE)
        pages_per_child = num_pages // num_children
        
        for i in range(num_children):
            child_start = start_idx + i * pages_per_child
            child_end = start_idx + (i + 1) * pages_per_child - 1 if i < num_children - 1 else end_idx
            
            child_node_id = f"{node_id}{i:03d}"
            child_node = build_tree_node(pages, child_start, child_end, child_node_id, depth + 1, progress_callback)
            node["nodes"].append(child_node)
    
    return node

def create_page_index(pages: List[Dict[str, any]], progress_callback=None) -> Dict[str, any]:
    if not pages:
        return {"title": "Empty Document", "node_id": "0000", "start_index": 0, "end_index": 0, "summary": "", "nodes": []}
    
    doc_preview = ""
    for page in pages[:3]:
        doc_preview += page['text'][:500] + "\n"
    
    prompt = f"Generate a short document title (max 10 words) for this document:\n\n{doc_preview[:1500]}"
    doc_title = call_ollama(prompt)
    if not doc_title:
        doc_title = "Document"
    else:
        doc_title = doc_title.strip().strip('"').strip("'")
    
    root_node = build_tree_node(pages, 0, len(pages) - 1, "0000", 0, progress_callback)
    root_node["title"] = doc_title
    
    tree_structure = {
        "document_title": doc_title,
        "total_pages": len(pages),
        "tree": root_node,
        "pages": pages
    }
    
    return tree_structure
