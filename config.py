import os

OLLAMA_API_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "tinyllama"
CHUNK_SIZE = 400
CHUNK_OVERLAP = 50
TOP_K_CHUNKS = 3
CACHE_DIR = "cache"
REQUEST_TIMEOUT = 120

MAX_PAGES_PER_NODE = 10
MAX_TOKENS_PER_NODE = 20000
TREE_MAX_DEPTH = 3

os.makedirs(CACHE_DIR, exist_ok=True)
