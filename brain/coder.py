"""Code generation using specialized coding model"""


class Coder:
    def __init__(self, router):
        self.router = router
        
    def generate_code(self, task: str, language: str = "python") -> str:
        """
        Generate code for specified task
        
        Args:
            task: Description of what code should do
            language: Programming language
            
        Returns:
            Generated code as string
        """
        prompt = f"""You are an expert {language} programmer. Write clean, working code.

Task: {task}

Requirements:
- Write production-ready code
- Include error handling
- Add minimal comments only where needed
- Follow best practices
- Return ONLY the code, no explanations

Generate the code now:"""

        return self.router.call_model("coder", prompt)
    
    def debug_code(self, code: str, error: str) -> str:
        """Debug code using reasoning model"""
        prompt = f"""Debug this code. The error is: {error}

Code:
```
{code}
```

Return:
1. What's wrong
2. Fixed code

Be concise."""

        return self.router.call_model("complex", prompt)
    
    def explain_code(self, code: str) -> str:
        """Explain what code does"""
        prompt = f"""Explain this code clearly and concisely:

```
{code}
```

Focus on what it does and how it works."""

        return self.router.call_model("general", prompt)
