"""Model router - directs requests to appropriate LLM provider"""

from typing import Dict, Any
from config.models import MODELS, GROQ_API_KEY, OLLAMA_BASE_URL
from brain.llm import GroqProvider, OllamaProvider


class ModelRouter:
    def __init__(self):
        self.groq = GroqProvider(GROQ_API_KEY)
        self.ollama = OllamaProvider(OLLAMA_BASE_URL)
        
    def call_model(self, role: str, prompt: str, json_mode: bool = False) -> Any:
        """
        Route to appropriate model based on role
        
        Args:
            role: Model role (intent, planner, coder, complex, general)
            prompt: Input prompt
            json_mode: Whether to expect JSON response
        """
        if role not in MODELS:
            raise ValueError(f"Unknown model role: {role}")
            
        config = MODELS[role]
        provider = config["provider"]
        model = config["model"]
        
        if provider == "groq":
            if json_mode:
                return self.groq.call_json(model, prompt)
            return self.groq.call(model, prompt)
        elif provider == "ollama":
            if not self.ollama.is_available():
                print(f"⚠️  Ollama not available, falling back to Groq")
                fallback = MODELS.get("general", MODELS["planner"])
                if json_mode:
                    return self.groq.call_json(fallback["model"], prompt)
                return self.groq.call(fallback["model"], prompt)
            if json_mode:
                return self.ollama.call_json(model, prompt)
            return self.ollama.call(model, prompt)
        else:
            raise ValueError(f"Unknown provider: {provider}")
    
    def get_status(self) -> Dict[str, Any]:
        """Check status of all providers"""
        return {
            "groq": bool(self.groq.api_key),
            "ollama": self.ollama.is_available(),
            "ollama_models": self.ollama.list_models() if self.ollama.is_available() else []
        }
