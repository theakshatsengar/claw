#!/bin/bash
# Quick start script for AI-OS

echo "🚀 AI-OS Quick Start"
echo "===================="
echo ""

# Check for Groq API key
if [ -z "$GROQ_API_KEY" ]; then
    echo "⚠️  GROQ_API_KEY not set"
    echo ""
    echo "Get your free API key from: https://console.groq.com"
    echo ""
    echo "Then set it:"
    echo "  export GROQ_API_KEY='your_key_here'"
    echo ""
    read -p "Enter your Groq API key (or press Enter to skip): " api_key
    if [ ! -z "$api_key" ]; then
        export GROQ_API_KEY="$api_key"
        echo "✓ API key set for this session"
    fi
fi

echo ""
echo "Starting AI-OS agent..."
echo ""

# Run with system python3
cd "$(dirname "$0")"
python3 main.py
