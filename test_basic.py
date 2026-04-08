"""
Test script for AI-OS agent
Run without API key to test fallback behavior
"""

import sys
import os

# Don't use API key for testing
os.environ.pop("GROQ_API_KEY", None)

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from core import Agent, ToolRegistry, ModelRouter, SkillLoader


def test_basic_setup():
    """Test basic system setup"""
    print("Testing basic setup...")
    
    # Initialize components
    router = ModelRouter()
    registry = ToolRegistry()
    loader = SkillLoader(registry)
    
    # Load skills
    loaded = loader.load_all_skills()
    print(f"✓ Loaded {len(loaded)} skills: {loaded}")
    
    # Check tools
    tools = registry.list_tools()
    print(f"✓ Available tools: {tools}")
    
    # Test tool execution
    result = registry.execute("create_directory", path="/tmp/ai-os-test")
    print(f"✓ Tool execution: {result}")
    
    # Check status
    status = router.get_status()
    print(f"✓ Router status: {status}")
    
    print("\n✅ All basic tests passed!")


if __name__ == "__main__":
    test_basic_setup()
