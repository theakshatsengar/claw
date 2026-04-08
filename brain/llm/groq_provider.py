"""Groq API provider for fast cloud inference"""

import requests
import os
import json
from typing import Dict, Any


class GroqProvider:
    def __init__(self, api_key: str = None):
        self.api_key = api_key or os.getenv("GROQ_API_KEY")
        self.base_url = "https://api.groq.com/openai/v1/chat/completions"
        
    def call(self, model: str, prompt: str, temperature: float = 0.7) -> str:
        """Call Groq API with specified model"""
        if not self.api_key:
            raise ValueError("GROQ_API_KEY not set")
            
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        payload = {
            "model": model,
            "messages": [
                {"role": "user", "content": prompt}
            ],
            "temperature": temperature
        }
        
        try:
            response = requests.post(
                self.base_url,
                headers=headers,
                json=payload,
                timeout=30
            )
            response.raise_for_status()
            return response.json()["choices"][0]["message"]["content"]
        except requests.exceptions.RequestException as e:
            return f"Error calling Groq API: {str(e)}"
    
    def call_json(self, model: str, prompt: str) -> Dict[str, Any]:
        """Call Groq API and parse JSON response"""
        response = self.call(model, prompt, temperature=0.1)
        try:
            # Extract JSON from response (handle markdown code blocks)
            if "```json" in response:
                response = response.split("```json")[1].split("```")[0].strip()
            elif "```" in response:
                response = response.split("```")[1].split("```")[0].strip()
            return json.loads(response)
        except json.JSONDecodeError:
            # Try to extract JSON object from text
            import re
            json_match = re.search(r'\{.*\}', response, re.DOTALL)
            if json_match:
                return json.loads(json_match.group())
            return {"error": "Failed to parse JSON", "raw": response}
