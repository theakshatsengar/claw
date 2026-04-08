# 🚀 AI-OS Quick Start Guide

## What You Just Built

A **multi-model AI agent system** that:
- Routes requests to specialized AI models based on task type
- Uses small models for fast classification (~300ms)
- Uses large models for complex planning (2-4s)
- Executes tools locally with full control
- Works with cloud APIs (Groq) or local models (Ollama)

## 🎯 Architecture Overview

```
┌─────────────┐
│ User Input  │
└──────┬──────┘
       ▼
┌────────────────────┐
│ Intent Classifier  │ ← Small model (8B) - FAST
│  "What is this?"   │   coding/system/files/general
└────────┬───────────┘
         ▼
┌────────────────────┐
│  Model Router      │ ← Routes to right model
└────────┬───────────┘
         ▼
┌────────────────────┐
│     Planner        │ ← Medium model (70B) - SMART
│  "How to do it?"   │   Creates step-by-step plan
└────────┬───────────┘
         ▼
┌────────────────────┐
│ Tool Execution     │ ← Execute locally
│  "Get it done!"    │   Files, terminal, code gen
└────────────────────┘
```

## 📁 What You Have

```
ai-os/
├── 🎯 main.py                    # Entry point - run this!
├── 🧪 demo.py                    # Demo script (no API needed)
├── 🧪 test_basic.py             # Test suite
├── ▶️  run.sh                    # Quick start script
├── 📝 README.md                  # Full documentation
│
├── core/                         # 🧠 Brain of the system
│   ├── agent.py                 # Main orchestrator
│   ├── router.py                # Multi-model routing
│   ├── registry.py              # Tool management
│   └── skill_loader.py          # Auto-load skills
│
├── brain/                        # 🤖 AI components
│   ├── llm/
│   │   ├── groq_provider.py    # Cloud API (fast)
│   │   └── ollama_provider.py  # Local models
│   ├── intent_classifier.py    # 8B model - categorize
│   ├── planner.py              # 70B model - plan
│   └── coder.py                # Coding model - generate
│
├── config/
│   └── models.py                # 🎛️ Model configuration
│
├── interfaces/
│   └── cli/
│       └── interface.py         # 💬 Chat interface
│
└── skills/                       # 🔧 Pluggable tools
    ├── system/                  # OS info, processes
    ├── terminal/                # Run commands
    ├── files/                   # File operations
    └── coding/                  # Code generation
```

## 🏃 Quick Start (3 Steps)

### Option 1: With Groq API (Recommended - Free & Fast)

```bash
# 1. Get free API key from https://console.groq.com
export GROQ_API_KEY="gsk_your_key_here"

# 2. Run the agent
cd ai-os
python3 main.py

# 3. Try it!
👤 You: build a python calculator
```

### Option 2: With Local Ollama

```bash
# 1. Install Ollama: https://ollama.com
curl -fsSL https://ollama.com/install.sh | sh

# 2. Pull models
ollama pull qwen2.5-coder
ollama pull llama3.1

# 3. Run agent
python3 main.py
```

### Option 3: Test Without AI (See How It Works)

```bash
# Run demo to see tool execution (no API needed)
python3 demo.py
```

## 💡 Example Commands

### Coding Tasks
```
build a python todo app
create a Next.js component
write a function to fetch weather data
debug this code: [paste code]
```

### System Tasks
```
show system info
list running processes
create folder /tmp/test
run command: ls -la
```

### File Operations
```
read file config.json
list files in /home
create directory myproject
write to test.txt: hello world
```

## 🎨 How to Add New Skills

Create `skills/myskill/skill.py`:

```python
def my_function(param: str):
    """Do something useful"""
    return f"Done: {param}"

def register(registry):
    registry.register(
        name="my_tool",
        description="What it does",
        execute=my_function,
        parameters={"param": "str"}
    )
```

**That's it!** Skills auto-load on startup.

## 🔧 Configuration

Edit `config/models.py`:

```python
MODELS = {
    "intent": {
        "provider": "groq",           # or "ollama"
        "model": "llama-3.1-8b-instant"
    },
    "coder": {
        "provider": "ollama",         # local coding
        "model": "qwen2.5-coder"
    }
}
```

## 🎯 What Makes This Special

1. **Multi-Model Intelligence**
   - Right model for right task
   - Small model for speed (intent)
   - Large model for strategy (planning)
   - Specialized model for coding

2. **Modular Design**
   - Add skills without touching core
   - Swap models easily
   - Mix cloud + local models

3. **Transparent Execution**
   - See what model is used
   - See the plan before execution
   - Full control over tools

4. **Production Ready**
   - Error handling
   - Fallback mechanisms
   - Works offline (with Ollama)

## 📊 Performance

| Task Type | Model Used | Latency |
|-----------|------------|---------|
| Intent classification | 8B | ~300ms |
| Simple question | 70B | ~1-2s |
| Code generation | Coder | ~3-10s |
| Complex reasoning | 120B | ~4-6s |

## 🐛 Troubleshooting

**"GROQ_API_KEY not set"**
```bash
export GROQ_API_KEY="gsk_..."
```

**"Ollama not available"**
```bash
# Install from https://ollama.com
ollama serve
```

**"No module named 'requests'"**
```bash
python3 -m pip install requests --break-system-packages
# or use system package
```

## 🚀 Next Steps

1. **Try Examples** → Run `python3 main.py` and test commands
2. **Add Skills** → Create custom tools in `skills/`
3. **Optimize Models** → Adjust model selection in `config/models.py`
4. **Add Interface** → Build Telegram bot, voice interface, etc.
5. **Add Memory** → Implement conversation history
6. **Add Web Search** → Create web skill with API calls

## 🎓 Understanding the Code

**Entry Point**: `main.py`
→ Loads `interfaces/cli/interface.py`
→ Initializes components
→ Starts interactive loop

**Request Flow**:
1. User input → `agent.run()`
2. `intent_classifier.classify()` → categorize
3. `planner.create_plan()` → strategize
4. `registry.execute()` → run tools
5. Return results

**Key Classes**:
- `Agent` - Orchestrates everything
- `ModelRouter` - Routes to right LLM
- `ToolRegistry` - Manages available tools
- `SkillLoader` - Auto-loads skills

## 📚 Resources

- **Groq API**: https://console.groq.com
- **Ollama**: https://ollama.com
- **Model Docs**: https://groq.com/models

## 🤝 Contributing

To add features:
1. Create skill in `skills/yourskill/skill.py`
2. Add model config in `config/models.py`
3. Extend `brain/` for new AI capabilities
4. Add interface in `interfaces/`

---

**You now have a production-ready multi-model AI agent!** 🎉

Run `python3 main.py` and start building!
