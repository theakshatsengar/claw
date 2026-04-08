# AI-OS - Multi-Model AI Agent

A modular AI agent system that intelligently routes tasks to specialized language models for optimal performance.

## 🎯 Architecture

```
User Input
    ↓
Intent Classifier (8B model - fast)
    ↓
Model Router
    ↓
Planner (70B model - strategic)
    ↓
Tool Execution
    ↓
Results
```

## 🧠 Model Roles

| Role | Model | Purpose |
|------|-------|---------|
| Intent Classification | llama-3.1-8b-instant | Fast categorization |
| Planning | llama-3.3-70b-versatile | Strategic planning |
| Code Generation | qwen2.5-coder | Code writing |
| Complex Reasoning | GPT-4 | Heavy logic tasks |

## 📁 Project Structure

```
ai-os/
├── main.py                 # Entry point
├── core/
│   ├── agent.py           # Main orchestrator
│   ├── router.py          # Model routing
│   ├── registry.py        # Tool management
│   └── skill_loader.py    # Dynamic skill loading
├── brain/
│   ├── llm/
│   │   ├── groq_provider.py    # Groq API client
│   │   └── ollama_provider.py  # Local Ollama client
│   ├── intent_classifier.py
│   ├── planner.py
│   └── coder.py
├── config/
│   └── models.py          # Model configuration
├── interfaces/
│   └── cli/
│       └── interface.py   # CLI interface
└── skills/                # Pluggable tools
    ├── system/
    ├── terminal/
    ├── files/
    └── coding/
```

## 🚀 Quick Start

### 1. Install Dependencies

```bash
cd ai-os
pip install -r requirements.txt
```

### 2. Set Up Groq API

Get your free API key from [Groq](https://console.groq.com)

```bash
export GROQ_API_KEY="your_api_key_here"
```

### 3. (Optional) Install Ollama for Local Models

```bash
# Install Ollama: https://ollama.com

# Pull coding model
ollama pull qwen2.5-coder

# Pull chat model
ollama pull llama3.1
```

### 4. Run the Agent

```bash
python main.py
```

## 💡 Usage Examples

### Basic Commands

```
👤 You: create a folder called test
👤 You: list files in current directory
👤 You: what is my system info?
```

### Coding Tasks

```
👤 You: build a python calculator class
👤 You: create a todo app in Next.js
👤 You: write a function to fetch data from an API
```

### System Tasks

```
👤 You: show running processes
👤 You: create directory /tmp/myproject
👤 You: read file config.json
```

## 🔧 Configuration

Edit `config/models.py` to customize model selection:

```python
MODELS = {
    "intent": {
        "provider": "groq",
        "model": "llama-3.1-8b-instant"
    },
    "coder": {
        "provider": "ollama",  # or "groq"
        "model": "qwen2.5-coder"
    }
}
```

## 🎨 Adding New Skills

Create a new skill in `skills/yourskill/skill.py`:

```python
def your_function(param: str):
    """Do something useful"""
    return f"Result: {param}"

def register(registry):
    registry.register(
        name="your_tool",
        description="What it does",
        execute=your_function,
        parameters={"param": "str"}
    )
```

Skills are auto-loaded on startup!

## 🧩 How It Works

1. **Intent Classification** (fast): User input → 8B model → categorize as coding/system/files/general
2. **Planning** (strategic): Create step-by-step plan using 70B model
3. **Execution**: Route each step to appropriate tool or specialized model
4. **Results**: Aggregate and display results

## 🎯 Performance

- Simple tasks: ~300ms (intent classification only)
- Complex planning: 2-4 seconds (70B model)
- Code generation: 3-10 seconds (depends on complexity)

## 🔑 Environment Variables

```bash
# Required for Groq
export GROQ_API_KEY="gsk_..."

# Optional
export OLLAMA_BASE_URL="http://localhost:11434"  # default
```

## 📝 CLI Commands

- `quit` / `exit` / `q` - Exit the agent
- `status` - Check provider status
- `tools` - List available tools

## 🛠️ Troubleshooting

**Ollama not available**: Agent will automatically fallback to Groq API

**API errors**: Check your `GROQ_API_KEY` is set correctly

**Slow responses**: First request may be slower; subsequent requests use cached models

## 🚧 Next Steps

- [ ] Add web search skill
- [ ] Add memory/context management
- [ ] Add streaming responses
- [ ] Add voice interface
- [ ] Add Telegram bot interface
- [ ] Add conversation history

## 📄 License

MIT License - See LICENSE file for details

## 🤝 Contributing

Feel free to add new skills, improve model routing, or enhance the planning logic!
