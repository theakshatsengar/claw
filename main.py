"""AI-OS - Multi-Model AI Agent System

A modular AI agent that routes tasks to specialized models:
- Small model for fast intent classification
- Medium model for planning
- Large model for complex reasoning  
- Coding model for code generation
"""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from interfaces.cli.interface import main

if __name__ == "__main__":
    main()
