import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

class Config:
    BASE_DIR = Path(__file__).resolve().parent.parent
    VAULT_DIR = BASE_DIR / "Vault"
    SOUL_DIR = VAULT_DIR / "Soul"

    # API Keys
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
    OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
    OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "qwen2.5:3b")

    # Constraints
    MAX_MEMORY = "8GB"

    @classmethod
    def initialize_vault(cls):
        cls.VAULT_DIR.mkdir(parents=True, exist_ok=True)
        cls.SOUL_DIR.mkdir(parents=True, exist_ok=True)

        files_to_create = {
            cls.SOUL_DIR / "SOUL_DEFAULT.md": "# Default Soul\n\nYou are a highly capable AI assistant.",
            cls.SOUL_DIR / "SOUL_TUTOR.md": "# Tutor Soul\n\nYou are an expert tutor who explains concepts clearly.",
            cls.SOUL_DIR / "SOUL_EMPATHY.md": "# Empathic Soul\n\nYou are a supportive, understanding assistant.",
            cls.VAULT_DIR / "USER.md": "# User Profile\n\nInformation about the user."
        }

        for path, content in files_to_create.items():
            if not path.exists():
                with open(path, "w") as f:
                    f.write(content)

if __name__ == "__main__":
    Config.initialize_vault()
    print("Vault initialized.")
