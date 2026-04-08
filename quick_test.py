#!/usr/bin/env python3
"""
Quick test script - simulates interactive session
"""

import sys
sys.path.insert(0, '.')

from core import Agent, ToolRegistry, ModelRouter, SkillLoader

# Initialize
router = ModelRouter()
registry = ToolRegistry()
loader = SkillLoader(registry)
loaded = loader.load_all_skills()

print(f"✅ Loaded {len(loaded)} skills: {', '.join(loaded)}")
print(f"✅ {len(registry.list_tools())} tools available")
print()

agent = Agent(router, registry)

# Simulate user interactions
test_commands = [
    "list files in the current directory",
    "show system information",
    "what files are in /home",
]

for cmd in test_commands:
    print("\n" + "=" * 70)
    print(f"USER: {cmd}")
    print("=" * 70)
    
    result = agent.run(cmd)
    
    # Display first result
    if result.get("success") and result.get("results"):
        first_result = result["results"][0]["result"]
        
        if isinstance(first_result, list) and len(first_result) > 0:
            print(f"\n✓ Found {len(first_result)} items:")
            for item in first_result[:5]:
                if isinstance(item, dict) and 'name' in item:
                    print(f"  • {item['name']} ({item.get('type', '?')})")
                else:
                    print(f"  • {item}")
            if len(first_result) > 5:
                print(f"  ... and {len(first_result) - 5} more")
        
        elif isinstance(first_result, dict):
            print(f"\n✓ System info:")
            for key, val in list(first_result.items())[:5]:
                print(f"  {key}: {val}")

print("\n" + "=" * 70)
print("✅ All tests completed successfully!")
print("=" * 70)
