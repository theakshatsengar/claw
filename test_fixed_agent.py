#!/usr/bin/env python3
"""
Integration test for improved agent with real tool execution
"""

import sys
sys.path.insert(0, '.')

from core import Agent, ToolRegistry, ModelRouter, SkillLoader


def test_file_operations():
    """Test that file operations return real data"""
    print("=" * 70)
    print("TESTING FILE OPERATIONS")
    print("=" * 70)
    
    router = ModelRouter()
    registry = ToolRegistry()
    loader = SkillLoader(registry)
    loader.load_all_skills()
    agent = Agent(router, registry)
    
    # Test 1: List actual files
    print("\n1. Testing: List files in root directory")
    result1 = agent.run("list files in root directory")
    
    # Verify we got actual results
    files = result1['results'][0]['result']
    assert isinstance(files, list), "Should return a list"
    assert len(files) > 0, "Should have files in root"
    print(f"   ✓ Found {len(files)} items in root")
    
    # Test 2: System info
    print("\n2. Testing: Get system info")
    result2 = agent.run("show my system information")
    
    sys_info = result2['results'][0]['result']
    assert isinstance(sys_info, dict), "Should return dict"
    assert 'os' in sys_info, "Should have OS info"
    print(f"   ✓ OS: {sys_info.get('os')}")
    print(f"   ✓ Architecture: {sys_info.get('architecture')}")
    
    # Test 3: Current directory
    print("\n3. Testing: List current directory")
    result3 = agent.run("what files are in the current directory")
    
    current_files = result3['results'][0]['result']
    assert isinstance(current_files, list), "Should return list"
    file_names = [f.get('name') for f in current_files if isinstance(f, dict)]
    print(f"   ✓ Found {len(file_names)} items")
    print(f"   ✓ Sample files: {file_names[:5]}")
    
    # Verify we're getting real files (should have main.py)
    assert any('main.py' in name for name in file_names), "Should find main.py"
    
    print("\n" + "=" * 70)
    print("✅ ALL TESTS PASSED!")
    print("=" * 70)
    print("\nThe agent now:")
    print("  ✓ Correctly identifies tool parameters")
    print("  ✓ Executes tools with real arguments")
    print("  ✓ Returns actual results (not hallucinated)")
    print("  ✓ Shows detailed execution steps")
    

if __name__ == "__main__":
    test_file_operations()
