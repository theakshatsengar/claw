"""Task planner using medium/large model"""

from typing import Dict, Any, List


class Planner:
    def __init__(self, router):
        self.router = router
        
    def create_plan(self, user_input: str, intent: str, tools_registry) -> Dict[str, Any]:
        """
        Create execution plan for user request
        
        Args:
            user_input: User's request
            intent: Classified intent
            tools_registry: ToolRegistry instance with full tool info
            
        Returns:
            {
                "steps": [
                    {
                        "tool": "tool_name",
                        "action": "description",
                        "parameters": {}
                    }
                ],
                "reasoning": "why this plan"
            }
        """
        # Get detailed tool information
        tools_info = []
        for name, tool in tools_registry.tools.items():
            params_desc = ", ".join([f"{k}={v}" for k, v in tool.get("parameters", {}).items()])
            tools_info.append(f"- {name}({params_desc}): {tool['description']}")
        
        tools_list = "\n".join(tools_info)
        
        prompt = f"""You are an AI agent task planner. Create an execution plan with EXACT tool parameters.

User request: "{user_input}"
Intent: {intent}

Available tools (with parameters):
{tools_list}

IMPORTANT RULES:
1. Use EXACT tool names from the list above
2. Provide ALL required parameters with actual values from user request
3. For file paths, use "." for current directory, "/" for root
4. For list_directory: path parameter (default: ".")
5. For read_file: filepath parameter (full path)
6. For write_file: filepath and content parameters
7. For terminal: command parameter (shell command string)
8. For system_info: no parameters needed
9. Do NOT make up file names - use the tools to find them!

Return ONLY valid JSON:
{{
  "steps": [
    {{
      "tool": "exact_tool_name",
      "action": "brief description",
      "parameters": {{"param_name": "actual_value"}}
    }}
  ],
  "reasoning": "brief explanation"
}}

Examples:
- "list files in root" → {{"tool": "list_directory", "parameters": {{"path": "/"}}}}
- "show system info" → {{"tool": "system_info", "parameters": {{}}}}
- "run ls command" → {{"tool": "terminal", "parameters": {{"command": "ls -la"}}}}"""

        result = self.router.call_model("planner", prompt, json_mode=True)
        
        # Validate result
        if isinstance(result, dict) and "steps" in result:
            return result
        
        # Fallback plan
        return {
            "steps": [
                {
                    "tool": "respond",
                    "action": "Respond to user",
                    "parameters": {"message": "I'll help you with that."}
                }
            ],
            "reasoning": "Fallback plan"
        }
