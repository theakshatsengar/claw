#!/usr/bin/env python3
"""
Quick setup script for AI-OS agent
"""

import subprocess
import sys
import os


def main():
    print("🚀 AI-OS Setup Script")
    print("=" * 50)
    
    # Check Python version
    if sys.version_info < (3, 8):
        print("❌ Python 3.8+ required")
        return
    
    print("✓ Python version OK")
    
    # Install dependencies
    print("\n📦 Installing dependencies...")
    subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt", "-q"])
    print("✓ Dependencies installed")
    
    # Check Groq API key
    print("\n🔑 Checking Groq API key...")
    if os.getenv("GROQ_API_KEY"):
        print("✓ GROQ_API_KEY found")
    else:
        print("⚠️  GROQ_API_KEY not set")
        print("   Get your key from: https://console.groq.com")
        print("   Then run: export GROQ_API_KEY='your_key_here'")
    
    # Check Ollama
    print("\n🖥️  Checking Ollama...")
    try:
        import requests
        r = requests.get("http://localhost:11434/api/tags", timeout=2)
        if r.status_code == 200:
            models = [m["name"] for m in r.json().get("models", [])]
            print(f"✓ Ollama is running with {len(models)} models")
            if models:
                print(f"   Models: {', '.join(models[:3])}")
        else:
            print("⚠️  Ollama not responding")
    except:
        print("⚠️  Ollama not running (optional)")
        print("   Install from: https://ollama.com")
        print("   Then run: ollama pull qwen2.5-coder")
    
    print("\n" + "=" * 50)
    print("✅ Setup complete!")
    print("\nRun the agent with:")
    print("  python main.py")
    print()


if __name__ == "__main__":
    main()
