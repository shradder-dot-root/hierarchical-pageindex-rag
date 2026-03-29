import requests
import json
from typing import Optional, Dict, Any
import config

def call_ollama(prompt: str, model: str = config.MODEL_NAME, stream: bool = False) -> Optional[str]:
    try:
        payload = {
            "model": model,
            "prompt": prompt,
            "stream": stream
        }
        
        response = requests.post(
            config.OLLAMA_API_URL,
            json=payload,
            timeout=config.REQUEST_TIMEOUT
        )
        
        if response.status_code == 200:
            result = response.json()
            return result.get("response", "").strip()
        elif response.status_code == 404:
            print(f"Error: Model '{model}' not found. Please run: ollama pull {model}")
            return None
        else:
            print(f"Error: Ollama API returned status code {response.status_code}")
            print(f"Response: {response.text}")
            return None
            
    except requests.exceptions.ConnectionError:
        print("Error: Could not connect to Ollama. Make sure Ollama is running.")
        return None
    except requests.exceptions.Timeout:
        print("Error: Request to Ollama timed out.")
        return None
    except Exception as e:
        print(f"Error calling Ollama API: {str(e)}")
        return None

def test_ollama_connection() -> bool:
    try:
        response = requests.get("http://localhost:11434/api/tags", timeout=5)
        return response.status_code == 200
    except:
        return False
