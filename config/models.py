"""Model configuration for multi-model agent"""

import os
from pathlib import Path

# Load .env file if it exists
env_file = Path(__file__).parent.parent / ".env"
if env_file.exists():
    with open(env_file) as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                key, value = line.split("=", 1)
                os.environ.setdefault(key.strip(), value.strip())

MODELS = {
    "intent": {
        "provider": "groq",
        "model": "llama-3.1-8b-instant"
    },
    "planner": {
        "provider": "groq",
        "model": "llama-3.3-70b-versatile"
    },
    "coder": {
        "provider": "ollama",
        "model": "qwen2.5-coder"
    },
    "complex": {
        "provider": "groq",
        "model": "gpt-4o-mini"  # fallback to available model
    },
    "general": {
        "provider": "groq",
        "model": "llama-3.3-70b-versatile"
    }
}

# Provider settings (loaded from environment or .env file)
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
