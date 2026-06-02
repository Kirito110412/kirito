from models.local_client import LocalOllamaClient
from models.free_api_client import GeminiFreeClient

class ModelRouter:
    """Routes requests to the appropriate model based on complexity."""

    def __init__(self):
        self.local_client = LocalOllamaClient()
        self.cloud_client = GeminiFreeClient()

    def determine_complexity(self, prompt: str) -> str:
        """Heuristic to determine if a prompt requires heavy reasoning."""
        complex_keywords = ["analyze", "vision", "complex", "code", "architecture", "solve"]
        if any(kw in prompt.lower() for kw in complex_keywords) or len(prompt) > 500:
            return "cloud"
        return "local"

    def generate(self, prompt: str, force_model: str = None) -> str:
        target_model = force_model if force_model else self.determine_complexity(prompt)

        if target_model == "cloud":
            return self.cloud_client.generate(prompt)
        else:
            return self.local_client.generate(prompt)
