# 💡 AI-OS Usage Examples

## Example Sessions

### Example 1: Simple File Operations

```
👤 You: create a folder called myproject

🤔 Processing: create a folder called myproject
⚡ Classifying intent...
📋 Intent: files (confidence: 0.95)
🧠 Creating plan...
📝 Plan: Create directory using file operations
⚙️  Executing 1 step(s)...
  [1/1] create_directory: Create folder myproject
✅ Execution complete

🤖 Results:
[1] create_directory:
  result: Directory created: myproject
```

### Example 2: System Information

```
👤 You: what is my system info?

🤔 Processing: what is my system info?
⚡ Classifying intent...
📋 Intent: system (confidence: 0.98)
🧠 Creating plan...
📝 Plan: Retrieve system information
⚙️  Executing 1 step(s)...
  [1/1] system_info: Get system details
✅ Execution complete

🤖 Results:
[1] system_info:
  os: Linux
  architecture: x86_64
  processor: x86_64
  memory_total_kb: 1953744
  memory_available_kb: 358468
```

### Example 3: Code Generation (With API)

```
👤 You: write a python function to calculate fibonacci

🤔 Processing: write a python function to calculate fibonacci
⚡ Classifying intent...
📋 Intent: coding (confidence: 0.99)
🧠 Creating plan...
📝 Plan: Generate Python code for fibonacci calculation
⚙️  Executing 1 step(s)...
  [1/1] code_generator: Generate fibonacci function
✅ Execution complete

🤖 Results:
[1] code_generator:
def fibonacci(n):
    """Calculate nth Fibonacci number"""
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

def fibonacci_iterative(n):
    """Calculate nth Fibonacci number iteratively"""
    if n <= 1:
        return n
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b
```

### Example 4: Multi-Step Task

```
👤 You: create a project folder and add a readme file

🤔 Processing: create a project folder and add a readme file
⚡ Classifying intent...
📋 Intent: files (confidence: 0.92)
🧠 Creating plan...
📝 Plan: Create directory and write README
⚙️  Executing 2 step(s)...
  [1/2] create_directory: Create project folder
  [2/2] write_file: Create README.md
✅ Execution complete

🤖 Results:
[1] create_directory:
  result: Directory created: project
[2] write_file:
  result: File written: project/README.md
```

## Common Command Patterns

### File Operations
```
read file config.json
write to settings.py: import os
list files in /home/ubuntu
create directory src/components
```

### System Commands
```
show system info
list running processes
run command: ls -la
execute: ps aux | grep python
```

### Coding Tasks (requires API/Ollama)
```
build a python calculator class
create a todo app component in React
write a function to sort array
debug this code: [paste code]
explain this code: [paste code]
```

## Advanced Examples

### Example: Building a Full App

```
👤 You: build a Next.js todo app with login

Intent: coding
Plan:
  1. Create project structure
  2. Generate authentication code
  3. Generate todo components
  4. Create API routes
  5. Write documentation

Execution:
  [1/5] terminal: npx create-next-app todo-app
  [2/5] code_generator: Generate auth.js
  [3/5] code_generator: Generate TodoList.jsx
  [4/5] code_generator: Generate API routes
  [5/5] write_file: Create README.md
```

### Example: System Administration

```
👤 You: check disk usage and list large files

Intent: system
Plan:
  1. Get disk usage info
  2. Run find command for large files
  3. Format results

Execution:
  [1/3] terminal: df -h
  [2/3] terminal: find / -type f -size +100M
  [3/3] respond: Display formatted results
```

## Special Commands

### Status Check
```
👤 You: status

Status: {'groq': True, 'ollama': False, 'ollama_models': []}
```

### List Tools
```
👤 You: tools

Available tools:
read_file: Read contents of a file
write_file: Write content to a file
list_directory: List files and folders in a directory
create_directory: Create a new directory
code_generator: Generate code for a specific task
save_code: Save code to a file
respond: Respond to user with a message
terminal: Execute terminal commands
system_info: Get system information (OS, CPU, memory)
list_processes: List running processes
```

### Exit
```
👤 You: quit
👋 Goodbye!
```

## Tips

1. **Be specific**: "create Python calculator" is better than "make calculator"
2. **One task at a time**: Break complex requests into steps
3. **Check status**: Use `status` command to verify API/Ollama availability
4. **Test without AI**: Many tools work without API (files, system, terminal)

## Error Handling

### Missing API Key
```
👤 You: generate code

❌ Error: GROQ_API_KEY not set
Set it with: export GROQ_API_KEY='your_key'
```

### Invalid Command
```
👤 You: do something impossible

⚙️  Executing...
[1] respond: I need more specific instructions
```

## Performance Examples

| Command | Intent Time | Planning Time | Execution | Total |
|---------|-------------|---------------|-----------|-------|
| "system info" | 0ms (local) | 0ms | 10ms | ~10ms |
| "create folder" | 0ms | 0ms | 5ms | ~5ms |
| "generate code" | 300ms | 2s | 5s | ~7.3s |
| "complex plan" | 300ms | 4s | varies | ~4.3s+ |

*Times shown for local operations (no API) vs API operations

---

More examples in the full documentation!
