"""Fast intent classification using small model"""

from typing import Dict, Any


class IntentClassifier:
    def __init__(self, router):
        self.router = router
        
    def classify(self, user_input: str) -> Dict[str, Any]:
        """
        Classify user intent quickly using 8B model
        
        Returns:
            {
                "intent": "coding|system|files|web|general",
                "confidence": 0.0-1.0,
                "keywords": []
            }
        """
        prompt = f"""Classify the user's request into ONE category.

Categories:
- coding: Writing code, building apps, debugging, programming tasks
- system: System operations, process management, info commands
- files: File operations, reading, writing, organizing files
- web: Web searches, API calls, fetching data
- general: Questions, chat, explanations, other tasks

User request: "{user_input}"

Return ONLY valid JSON in this exact format:
{{
  "intent": "category_name",
  "confidence": 0.95,
  "keywords": ["key", "words"]
}}"""

        result = self.router.call_model("intent", prompt, json_mode=True)
        
        # Validate result
        if isinstance(result, dict) and "intent" in result:
            return result
        
        # Fallback to general if parsing failed
        return {
            "intent": "general",
            "confidence": 0.5,
            "keywords": []
        }
