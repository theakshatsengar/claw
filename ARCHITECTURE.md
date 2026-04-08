# 🏗️ AI-OS ARCHITECTURE - COMPLETE EXPLANATION

## 📂 EXACT FOLDER STRUCTURE

```
/home/ubuntu/cod3/ai-os/
│
├── 📄 Configuration & Setup
│   ├── .env                        # Your Groq API key (gsk_...)
│   ├── .env.example                # Template for .env
│   ├── .gitignore                  # Protects .env from git
│   ├── requirements.txt            # Dependencies (minimal)
│   └── run.sh                      # Quick launcher
│
├── 🚀 Entry Points & Tests
│   ├── main.py                     # ⭐ MAIN ENTRY POINT
│   ├── demo.py                     # Demo (no API needed)
│   ├── setup.py                    # Setup validator
│   ├── test_basic.py               # Basic tests
│   ├── test_fixed_agent.py         # Integration tests
│   └── quick_test.py               # Quick verification
│
├── 📚 Documentation
│   ├── README.md                   # Main docs
│   ├── QUICKSTART.md               # Quick start
│   ├── EXAMPLES.md                 # Usage examples
│   ├── PROJECT_SUMMARY.md          # Implementation details
│   └── FIX_SUMMARY.md              # Recent fixes
│
├── ⚙️ core/                        # 🧠 THE BRAIN
│   ├── __init__.py
│   ├── agent.py                    # Main orchestrator
│   ├── router.py                   # Model routing
│   ├── registry.py                 # Tool management
│   └── skill_loader.py             # Skill auto-loader
│
├── 🧠 brain/                       # AI MODELS
│   ├── __init__.py
│   ├── llm/
│   │   ├── __init__.py
│   │   ├── groq_provider.py        # Cloud API client
│   │   └── ollama_provider.py      # Local model client
│   ├── intent_classifier.py        # Fast 8B model
│   ├── planner.py                  # Strategic 70B model
│   └── coder.py                    # Code generation
│
├── 🎨 config/                      # SETTINGS
│   ├── __init__.py
│   └── models.py                   # Model configuration
│
├── 💬 interfaces/                  # USER INTERFACES
│   ├── __init__.py
│   └── cli/
│       └── interface.py            # Chat interface
│
└── 🔧 skills/                      # TOOLS (PLUGGABLE)
    ├── __init__.py
    ├── system/
    │   └── skill.py                # System info, processes
    ├── terminal/
    │   └── skill.py                # Command execution
    ├── files/
    │   └── skill.py                # File operations
    └── coding/
        └── skill.py                # Code generation
```

---

## 🔄 HOW EVERYTHING WORKS - COMPLETE FLOW

### 1️⃣ STARTUP SEQUENCE

```
python3 main.py
    ↓
main.py imports interfaces/cli/interface.py
    ↓
CLIInterface.__init__() runs:
    │
    ├─→ Creates ModelRouter (from core/router.py)
    │   ├─→ Loads .env file via config/models.py
    │   ├─→ Initializes GroqProvider (brain/llm/groq_provider.py)
    │   └─→ Initializes OllamaProvider (brain/llm/ollama_provider.py)
    │
    ├─→ Creates ToolRegistry (from core/registry.py)
    │   └─→ Empty registry ready to hold tools
    │
    ├─→ Creates SkillLoader (from core/skill_loader.py)
    │   └─→ Scans skills/ directory
    │       ├─→ Loads skills/system/skill.py
    │       ├─→ Loads skills/terminal/skill.py
    │       ├─→ Loads skills/files/skill.py
    │       └─→ Loads skills/coding/skill.py
    │       
    │       Each skill calls registry.register() to add tools:
    │           • system_info()
    │           • list_processes()
    │           • terminal(command)
    │           • read_file(filepath)
    │           • write_file(filepath, content)
    │           • list_directory(path)
    │           • create_directory(path)
    │           • code_generator(description)
    │           • save_code(filepath, code)
    │           • respond(message)
    │
    └─→ Creates Agent (from core/agent.py)
        ├─→ Stores router, registry
        ├─→ Creates IntentClassifier (brain/intent_classifier.py)
        ├─→ Creates Planner (brain/planner.py)
        └─→ Creates Coder (brain/coder.py)

✅ System Ready - Displays CLI prompt
```

---

### 2️⃣ USER REQUEST FLOW (Example: "list files in root directory")

```
┌─────────────────────────────────────────────────────────────┐
│ 👤 USER: "list files in root directory"                    │
└────────────────────┬────────────────────────────────────────┘
                     ▼
┌─────────────────────────────────────────────────────────────┐
│ interfaces/cli/interface.py                                 │
│   CLIInterface.run() → user_input captured                  │
│   Calls: agent.run(user_input)                              │
└────────────────────┬────────────────────────────────────────┘
                     ▼
┌─────────────────────────────────────────────────────────────┐
│ core/agent.py - Agent.run()                                 │
│                                                              │
│ STEP 1: INTENT CLASSIFICATION (⚡ FAST - 300ms)            │
│   ├─→ Calls: intent_classifier.classify(user_input)        │
│   │   └─→ brain/intent_classifier.py                       │
│   │       └─→ Calls router.call_model("intent", prompt)    │
│   │           └─→ core/router.py                           │
│   │               └─→ config/models.py: intent = "groq"    │
│   │                   └─→ brain/llm/groq_provider.py       │
│   │                       └─→ API call to Groq             │
│   │                           Model: llama-3.1-8b-instant  │
│   │                           Prompt: "Classify: list..."  │
│   │                           Response: JSON               │
│   │                                                         │
│   └─→ Result: {"intent": "files", "confidence": 0.95}     │
│                                                              │
└────────────────────┬────────────────────────────────────────┘
                     ▼
┌─────────────────────────────────────────────────────────────┐
│ STEP 2: PLAN GENERATION (🧠 STRATEGIC - 2-4s)              │
│   ├─→ Calls: planner.create_plan(input, intent, registry) │
│   │   └─→ brain/planner.py                                │
│   │       │                                                 │
│   │       ├─→ Gets tool info from registry:                │
│   │       │   • list_directory(path=str): List files...    │
│   │       │   • read_file(filepath=str): Read file...      │
│   │       │   • system_info(): Get system info...          │
│   │       │   • etc...                                      │
│   │       │                                                 │
│   │       ├─→ Builds detailed prompt with:                 │
│   │       │   - User request                               │
│   │       │   - Intent: "files"                            │
│   │       │   - All available tools with parameters        │
│   │       │   - Examples of correct usage                  │
│   │       │   - Rules for parameter extraction             │
│   │       │                                                 │
│   │       └─→ Calls router.call_model("planner", prompt)  │
│   │           └─→ config/models.py: planner = "groq"      │
│   │               └─→ brain/llm/groq_provider.py          │
│   │                   └─→ API call to Groq                │
│   │                       Model: llama-3.3-70b-versatile  │
│   │                       Prompt: "Create plan..."         │
│   │                                                         │
│   └─→ Result: {                                            │
│         "steps": [                                          │
│           {                                                 │
│             "tool": "list_directory",                      │
│             "action": "List files in root",                │
│             "parameters": {"path": "/"}                    │
│           }                                                 │
│         ],                                                  │
│         "reasoning": "Use list_directory with path='/'"   │
│       }                                                     │
│                                                              │
└────────────────────┬────────────────────────────────────────┘
                     ▼
┌─────────────────────────────────────────────────────────────┐
│ STEP 3: EXECUTION (⚙️ RUNS ACTUAL TOOLS)                   │
│   │                                                          │
│   ├─→ For each step in plan:                               │
│   │   │                                                      │
│   │   ├─→ Step 1: tool="list_directory"                    │
│   │   │          params={"path": "/"}                      │
│   │   │                                                      │
│   │   ├─→ Validate tool exists in registry                 │
│   │   │   └─→ core/registry.py                             │
│   │   │       └─→ tools["list_directory"] ✓ exists        │
│   │   │                                                      │
│   │   ├─→ Execute: registry.execute("list_directory",     │
│   │   │                              path="/")             │
│   │   │   └─→ core/registry.py                             │
│   │   │       └─→ Calls tool["execute"](path="/")         │
│   │   │           └─→ skills/files/skill.py                │
│   │   │               └─→ list_directory(path="/")        │
│   │   │                   └─→ Uses Python Path().iterdir()│
│   │   │                       └─→ Scans filesystem        │
│   │   │                           └─→ Returns real files  │
│   │   │                                                      │
│   │   └─→ Result: [                                        │
│   │         {"name": "bin", "type": "dir", "size": 0},    │
│   │         {"name": "boot", "type": "dir", "size": 0},   │
│   │         {"name": "dev", "type": "dir", "size": 0},    │
│   │         {"name": "etc", "type": "dir", "size": 0},    │
│   │         {"name": "home", "type": "dir", "size": 0},   │
│   │         ... 24 items total                             │
│   │       ]                                                 │
│   │                                                          │
│   └─→ Returns: {                                            │
│         "success": True,                                    │
│         "intent": "files",                                  │
│         "plan": {...},                                      │
│         "results": [                                        │
│           {                                                 │
│             "step": 1,                                      │
│             "tool": "list_directory",                      │
│             "action": "List files in root",                │
│             "result": [list of 24 items],                  │
│             "parameters_used": {"path": "/"}               │
│           }                                                 │
│         ]                                                   │
│       }                                                     │
│                                                              │
└────────────────────┬────────────────────────────────────────┘
                     ▼
┌─────────────────────────────────────────────────────────────┐
│ STEP 4: DISPLAY RESULTS                                     │
│   └─→ interfaces/cli/interface.py                          │
│       └─→ Formats and displays:                            │
│                                                              │
│           🤖 Results:                                       │
│           [Step 1] list_directory({'path': '/'}):          │
│             • bin (dir)                                     │
│             • boot (dir)                                    │
│             • dev (dir)                                     │
│             • etc (dir)                                     │
│             • home (dir)                                    │
│             • lib (dir)                                     │
│             ... and 18 more                                 │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

---

## 🔍 DETAILED COMPONENT BREAKDOWN

### 📁 config/models.py
**What it does**: Central configuration for all models

```python
# Loads .env file automatically
# Defines which model handles what:

MODELS = {
    "intent": {
        "provider": "groq",              # Use Groq API
        "model": "llama-3.1-8b-instant"  # Fast 8B model
    },
    "planner": {
        "provider": "groq",                    # Use Groq API
        "model": "llama-3.3-70b-versatile"    # Smart 70B model
    },
    "coder": {
        "provider": "ollama",           # Use local Ollama
        "model": "qwen2.5-coder"        # Coding specialist
    }
}

GROQ_API_KEY = os.getenv("GROQ_API_KEY")  # From .env
OLLAMA_BASE_URL = "http://localhost:11434"
```

---

### 🔀 core/router.py - ModelRouter
**What it does**: Routes requests to the right LLM provider

```python
class ModelRouter:
    def call_model(self, role, prompt, json_mode=False):
        # Gets config for role (intent, planner, coder, etc.)
        config = MODELS[role]
        
        # Route to provider
        if config["provider"] == "groq":
            return self.groq.call(config["model"], prompt)
        elif config["provider"] == "ollama":
            return self.ollama.call(config["model"], prompt)
```

**Example flow**:
- `router.call_model("intent", "classify this...")` 
  → Groq API with llama-3.1-8b-instant
- `router.call_model("planner", "create plan...")`
  → Groq API with llama-3.3-70b-versatile
- `router.call_model("coder", "write code...")`
  → Ollama with qwen2.5-coder

---

### 🗂️ core/registry.py - ToolRegistry
**What it does**: Manages all available tools

```python
class ToolRegistry:
    def __init__(self):
        self.tools = {}  # Dictionary of all tools
    
    def register(self, name, description, execute, parameters):
        # Called by each skill to register its tools
        self.tools[name] = {
            "name": name,
            "description": description,
            "execute": execute,       # Function to call
            "parameters": parameters  # What params it needs
        }
    
    def execute(self, name, **kwargs):
        # Execute a tool with parameters
        tool = self.tools[name]
        return tool["execute"](**kwargs)
```

**Example**:
```python
# A skill registers:
registry.register(
    name="list_directory",
    description="List files in a directory",
    execute=list_directory_function,
    parameters={"path": "str"}
)

# Later, agent executes:
result = registry.execute("list_directory", path="/")
# Calls: list_directory_function(path="/")
```

---

### 🔌 core/skill_loader.py - SkillLoader
**What it does**: Automatically discovers and loads skills

```python
class SkillLoader:
    def load_all_skills(self):
        # Scan skills/ directory
        for skill_dir in Path("skills/").iterdir():
            skill_file = skill_dir / "skill.py"
            if skill_file.exists():
                # Import the module
                module = importlib.import_module(f"skills.{skill_dir.name}.skill")
                # Call its register function
                module.register(self.registry)
```

**Example**: When loading `skills/files/skill.py`:
```python
# skill.py has:
def register(registry):
    registry.register("read_file", "Read file", read_file, {"filepath": "str"})
    registry.register("write_file", "Write file", write_file, {...})
    registry.register("list_directory", "List dir", list_directory, {...})
```

---

### 🎯 core/agent.py - Agent (MAIN ORCHESTRATOR)
**What it does**: Coordinates the entire request flow

```python
class Agent:
    def run(self, user_input):
        # 1. Classify intent (fast model)
        intent = self.intent_classifier.classify(user_input)
        
        # 2. Create plan (strategic model)
        plan = self.planner.create_plan(user_input, intent, self.registry)
        
        # 3. Execute each step
        results = []
        for step in plan["steps"]:
            result = self.registry.execute(
                step["tool"],
                **step["parameters"]
            )
            results.append(result)
        
        # 4. Return results
        return {"success": True, "results": results}
```

---

### ⚡ brain/intent_classifier.py
**What it does**: Fast categorization using 8B model (~300ms)

```python
class IntentClassifier:
    def classify(self, user_input):
        prompt = f"""
        Classify: "{user_input}"
        
        Categories: coding, system, files, web, general
        
        Return JSON: {{"intent": "category", "confidence": 0.95}}
        """
        
        result = self.router.call_model("intent", prompt, json_mode=True)
        return result  # {"intent": "files", "confidence": 0.95}
```

---

### 🧩 brain/planner.py
**What it does**: Creates execution plan using 70B model

```python
class Planner:
    def create_plan(self, user_input, intent, tools_registry):
        # Get all tools with their parameters
        tools_info = []
        for name, tool in tools_registry.tools.items():
            params = tool["parameters"]
            tools_info.append(f"{name}({params}): {tool['description']}")
        
        prompt = f"""
        User: "{user_input}"
        Intent: {intent}
        
        Available tools:
        {tools_info}
        
        Examples:
        - "list root" → {{"tool": "list_directory", "parameters": {{"path": "/"}}}}
        
        Create execution plan with EXACT parameters.
        Return JSON.
        """
        
        plan = self.router.call_model("planner", prompt, json_mode=True)
        return plan
```

---

### 🔧 skills/files/skill.py (Example Skill)
**What it does**: Provides file operation tools

```python
def list_directory(path="."):
    """List files in directory"""
    items = []
    for item in Path(path).iterdir():
        items.append({
            "name": item.name,
            "type": "dir" if item.is_dir() else "file",
            "size": item.stat().st_size if item.is_file() else 0
        })
    return items

def register(registry):
    """Register tools with registry"""
    registry.register(
        name="list_directory",
        description="List files and folders in a directory",
        execute=list_directory,
        parameters={"path": "str"}
    )
    registry.register("read_file", ..., read_file, ...)
    registry.register("write_file", ..., write_file, ...)
```

---

## 🎭 WHY THIS ARCHITECTURE WORKS

### 1. **Separation of Concerns**
- **Config** → Model settings
- **Core** → Orchestration logic
- **Brain** → AI models
- **Skills** → Actual work
- **Interfaces** → User interaction

### 2. **Modularity**
- Add new skill? Drop file in `skills/newskill/skill.py`
- Change model? Edit `config/models.py`
- Add interface? Create `interfaces/telegram/interface.py`

### 3. **Multi-Model Intelligence**
- Fast model (8B) for quick decisions
- Large model (70B) for complex planning
- Specialized model for coding
- Right tool for right job = efficiency

### 4. **Plugin System**
- Skills auto-discovered and loaded
- No hardcoded tool lists
- Easy to extend without touching core

### 5. **Transparency**
- See what model is used
- See parameters before execution
- See actual results
- Full debugging visibility

---

## 🚀 HOW TO ADD YOUR OWN SKILL

Create `skills/weather/skill.py`:

```python
import requests

def get_weather(city: str):
    """Get weather for a city"""
    # Your implementation
    return f"Weather in {city}: Sunny, 72°F"

def register(registry):
    """Auto-called by skill loader"""
    registry.register(
        name="get_weather",
        description="Get weather for a city",
        execute=get_weather,
        parameters={"city": "str"}
    )
```

That's it! On next startup:
- ✅ Skill auto-discovered
- ✅ Tool registered
- ✅ Available to planner
- ✅ User can say "what's the weather in NYC"

---

## 📊 DATA FLOW SUMMARY

```
User Input
    ↓
CLI Interface captures it
    ↓
Agent.run() orchestrates:
    ├─→ IntentClassifier (8B model) → "files"
    ├─→ Planner (70B model) → {steps with params}
    └─→ For each step:
        └─→ Registry.execute(tool, **params)
            └─→ Skill function runs
                └─→ Real filesystem/system operation
                    └─→ Returns actual data
    ↓
Results formatted and displayed
    ↓
User sees real, accurate information
```

---

**This is how your multi-model AI agent works!** 🎉

Every component has a clear role, and they work together to provide intelligent, accurate responses using the right model for each task.
