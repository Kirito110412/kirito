import requests
import json
from core.config import Config

class LocalOllamaClient:
    """Client for local Ollama instance (e.g., Qwen 2.5 3B)."""

    def __init__(self):
        self.base_url = Config.OLLAMA_BASE_URL
        self.model = Config.OLLAMA_MODEL

    def generate(self, prompt: str) -> str:
        url = f"{self.base_url}/api/generate"
        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": False
        }
        try:
            response = requests.post(url, json=payload, timeout=30)
            response.raise_for_status()
            return response.json().get("response", "")
        except Exception as e:
            print(f"Ollama generation error: {e}")
            return f"Error: {e}"
