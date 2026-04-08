"""
Demo script showing AI-OS capabilities
Run this with: python3 demo.py
"""

import sys
import os

# Example: Set API key programmatically for demo
# os.environ["GROQ_API_KEY"] = "your_key_here"

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from core import Agent, ToolRegistry, ModelRouter, SkillLoader


def demo_without_api():
    """Demo showing the system works without API (using fallback)"""
    print("=" * 60)
    print("AI-OS DEMO - System Capabilities")
    print("=" * 60)
    print()
    
    # Initialize
    print("1️⃣  Initializing agent...")
    router = ModelRouter()
    registry = ToolRegistry()
    loader = SkillLoader(registry)
    
    # Load skills
    loaded = loader.load_all_skills()
    print(f"   ✓ Loaded {len(loaded)} skills")
    print(f"   ✓ Available tools: {len(registry.list_tools())}")
    print()
    
    # Demo system info
    print("2️⃣  Getting system information...")
    result = registry.execute("system_info")
    for key, value in result.items():
        print(f"   {key}: {value}")
    print()
    
    # Demo file operations
    print("3️⃣  Testing file operations...")
    registry.execute("create_directory", path="/tmp/ai-os-demo")
    print("   ✓ Created directory: /tmp/ai-os-demo")
    
    registry.execute("write_file", 
                    filepath="/tmp/ai-os-demo/test.txt",
                    content="Hello from AI-OS!")
    print("   ✓ Created file: /tmp/ai-os-demo/test.txt")
    
    content = registry.execute("read_file", filepath="/tmp/ai-os-demo/test.txt")
    print(f"   ✓ File content: {content}")
    
    files = registry.execute("list_directory", path="/tmp/ai-os-demo")
    print(f"   ✓ Directory listing: {files}")
    print()
    
    # Demo terminal
    print("4️⃣  Testing terminal execution...")
    result = registry.execute("terminal", command="echo 'AI-OS is running!'")
    if result.get("success"):
        print(f"   ✓ Output: {result['stdout'].strip()}")
    print()
    
    # Status
    print("5️⃣  Provider status:")
    status = router.get_status()
    print(f"   Groq API: {'✓ Available' if status['groq'] else '✗ Not configured'}")
    print(f"   Ollama: {'✓ Running' if status['ollama'] else '✗ Not running'}")
    if status['ollama_models']:
        print(f"   Local models: {', '.join(status['ollama_models'][:3])}")
    print()
    
    print("=" * 60)
    print("✅ Demo complete!")
    print()
    print("To use with AI models:")
    print("  1. Get Groq API key: https://console.groq.com")
    print("  2. export GROQ_API_KEY='your_key'")
    print("  3. python3 main.py")
    print()
    print("Or install Ollama for local models:")
    print("  1. Install from: https://ollama.com")
    print("  2. ollama pull qwen2.5-coder")
    print("  3. python3 main.py")
    print("=" * 60)


if __name__ == "__main__":
    demo_without_api()
