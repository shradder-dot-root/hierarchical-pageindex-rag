import re
from typing import List, Dict, Tuple, Optional, Set
import config
from llm import call_ollama

def format_tree_for_llm(node: Dict[str, any], depth: int = 0) -> str:
    indent = "  " * depth
    text = f"{indent}- [{node['node_id']}] {node['title']} (Pages {node['start_index']+1}-{node['end_index']+1})\n"
    text += f"{indent}  Summary: {node['summary']}\n"
    
    if node.get('nodes'):
        for child in node['nodes']:
            text += format_tree_for_llm(child, depth + 1)
    
    return text

def navigate_tree(question: str, tree: Dict[str, any], max_depth: int = 2) -> List[str]:
    selected_node_ids = []
    
    def explore_node(node: Dict[str, any], depth: int) -> bool:
        if depth >= max_depth:
            selected_node_ids.append(node['node_id'])
            return True
        
        if not node.get('nodes'):
            selected_node_ids.append(node['node_id'])
            return True
        
        children_text = ""
        for child in node['nodes']:
            children_text += f"- [{child['node_id']}] {child['title']}\n  Summary: {child['summary']}\n\n"
        
        prompt = f"""Given these sections from a document, which section(s) are most relevant to answer the question?

Question: {question}

Sections:
{children_text}

Return ONLY the node IDs (comma-separated) of the most relevant sections.
Return format: 0000001,0000002
Return ONLY the IDs, no explanation."""
        
        response = call_ollama(prompt)
        
        if not response:
            selected_node_ids.append(node['node_id'])
            return False
        
        selected_ids = re.findall(r'\d{4,}', response)
        
        if not selected_ids:
            selected_node_ids.append(node['node_id'])
            return False
        
        for child in node['nodes']:
            if child['node_id'] in selected_ids:
                explore_node(child, depth + 1)
        
        return True
    
    explore_node(tree, 0)
    
    return selected_node_ids if selected_node_ids else [tree['node_id']]

def get_pages_from_nodes(node_ids: List[str], tree: Dict[str, any], pages: List[Dict[str, any]]) -> Tuple[List[Dict[str, any]], List[int]]:
    page_ranges = set()
    
    def find_node(node: Dict[str, any], target_id: str) -> Optional[Dict[str, any]]:
        if node['node_id'] == target_id:
            return node
        for child in node.get('nodes', []):
            result = find_node(child, target_id)
            if result:
                return result
        return None
    
    for node_id in node_ids:
        node = find_node(tree, node_id)
        if node:
            for i in range(node['start_index'], node['end_index'] + 1):
                page_ranges.add(i)
    
    selected_indices = sorted(list(page_ranges))[:config.TOP_K_CHUNKS * 3]
    selected_pages = [pages[i] for i in selected_indices if i < len(pages)]
    selected_page_nums = [page['page_number'] for page in selected_pages]
    
    return selected_pages, selected_page_nums

def retrieve_relevant_pages(question: str, tree_structure: Dict[str, any]) -> Tuple[List[Dict[str, any]], List[int]]:
    tree = tree_structure['tree']
    pages = tree_structure['pages']
    
    selected_node_ids = navigate_tree(question, tree)
    
    selected_pages, selected_page_nums = get_pages_from_nodes(selected_node_ids, tree, pages)
    
    if not selected_pages:
        selected_pages = pages[:config.TOP_K_CHUNKS]
        selected_page_nums = [page['page_number'] for page in selected_pages]
    
    return selected_pages, selected_page_nums


def generate_answer(question: str, selected_pages: List[Dict[str, any]]) -> str:
    context = ""
    for page in selected_pages:
        context += f"[Page {page['page_number']}]\n{page['text']}\n\n"
    
    answer_prompt = f"""Answer the question based ONLY on the provided context below. If the answer cannot be found in the context, respond with "I don't know based on the provided context."

Context:
{context}

Question: {question}

Answer:"""

    answer = call_ollama(answer_prompt)
    
    if not answer:
        return "Error: Could not generate an answer. Please check your Ollama connection."
    
    return answer

def answer_question(question: str, tree_structure: Dict[str, any]) -> Dict[str, any]:
    selected_pages, selected_page_nums = retrieve_relevant_pages(question, tree_structure)
    
    answer = generate_answer(question, selected_pages)
    
    return {
        "question": question,
        "answer": answer,
        "selected_page_numbers": selected_page_nums,
        "selected_pages": selected_pages
    }
