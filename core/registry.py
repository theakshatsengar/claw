"""Tool registry - manages available tools/skills"""

from typing import Dict, Any, List, Callable


class ToolRegistry:
    def __init__(self):
        self.tools: Dict[str, Dict[str, Any]] = {}
        
    def register(self, name: str, description: str, execute: Callable, parameters: Dict = None):
        """Register a new tool"""
        self.tools[name] = {
            "name": name,
            "description": description,
            "parameters": parameters or {},
            "execute": execute
        }
        
    def get(self, name: str) -> Dict[str, Any]:
        """Get tool by name"""
        return self.tools.get(name)
    
    def list_tools(self) -> List[str]:
        """List all tool names"""
        return list(self.tools.keys())
    
    def get_tool_descriptions(self) -> str:
        """Get formatted tool descriptions"""
        descriptions = []
        for name, tool in self.tools.items():
            descriptions.append(f"{name}: {tool['description']}")
        return "\n".join(descriptions)
    
    def execute(self, name: str, **kwargs) -> Any:
        """Execute a tool"""
        tool = self.get(name)
        if not tool:
            return f"Tool '{name}' not found"
        
        try:
            return tool["execute"](**kwargs)
        except Exception as e:
            return f"Error executing {name}: {str(e)}"
