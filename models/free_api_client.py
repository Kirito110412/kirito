import requests
from core.config import Config

class GeminiFreeClient:
    """Client for Gemini Free Tier REST API for heavy reasoning/vision."""

    def __init__(self):
        self.api_key = Config.GEMINI_API_KEY
        self.base_url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent"

    def generate(self, prompt: str) -> str:
        if not self.api_key:
            return "Error: Gemini API key not set."

        url = f"{self.base_url}?key={self.api_key}"
        headers = {'Content-Type': 'application/json'}
        payload = {
            "contents": [{
                "parts": [{"text": prompt}]
            }]
        }

        try:
            response = requests.post(url, headers=headers, json=payload, timeout=60)
            response.raise_for_status()
            data = response.json()
            return data.get("candidates", [{}])[0].get("content", {}).get("parts", [{}])[0].get("text", "")
        except Exception as e:
            print(f"Gemini API error: {e}")
            return f"Error: {e}"
