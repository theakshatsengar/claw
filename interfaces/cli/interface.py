"""CLI interface for the agent"""

import sys
from core import Agent, ToolRegistry, ModelRouter, SkillLoader


class CLIInterface:
    def __init__(self):
        print("🚀 Initializing AI-OS Agent...")
        
        # Initialize components
        self.router = ModelRouter()
        self.registry = ToolRegistry()
        self.loader = SkillLoader(self.registry)
        
        # Load all skills
        print("📦 Loading skills...")
        loaded = self.loader.load_all_skills()
        print(f"✅ Loaded {len(loaded)} skills: {', '.join(loaded)}")
        
        # Create agent
        self.agent = Agent(self.router, self.registry)
        
        # Check status
        status = self.router.get_status()
        print(f"🔌 Groq API: {'✓' if status['groq'] else '✗'}")
        print(f"🖥️  Ollama: {'✓' if status['ollama'] else '✗'}")
        if status['ollama']:
            print(f"   Models: {', '.join(status['ollama_models'][:3])}")
        print()
        
    def run(self):
        """Run interactive CLI"""
        print("💬 AI-OS Agent Ready! (type 'quit' to exit)")
        print("=" * 60)
        
        while True:
            try:
                user_input = input("\n👤 You: ").strip()
                
                if not user_input:
                    continue
                    
                if user_input.lower() in ['quit', 'exit', 'q']:
                    print("👋 Goodbye!")
                    break
                
                if user_input.lower() == 'status':
                    status = self.router.get_status()
                    print(f"Status: {status}")
                    continue
                
                if user_input.lower() == 'tools':
                    print("Available tools:")
                    print(self.registry.get_tool_descriptions())
                    continue
                
                # Execute request
                result = self.agent.run(user_input)
                
                # Display results
                if result.get("success"):
                    print("\n🤖 Results:")
                    for step_result in result.get("results", []):
                        step_num = step_result.get("step")
                        tool = step_result.get("tool")
                        output = step_result.get("result")
                        params = step_result.get("parameters_used", {})
                        
                        print(f"\n[Step {step_num}] {tool}({params}):")
                        
                        # Format output based on type
                        if isinstance(output, dict):
                            for key, value in output.items():
                                if isinstance(value, str) and len(value) > 200:
                                    print(f"  {key}: {value[:200]}...")
                                else:
                                    print(f"  {key}: {value}")
                        elif isinstance(output, list):
                            if len(output) > 0 and isinstance(output[0], dict):
                                # List of dicts (like file listings)
                                for item in output[:20]:  # Show first 20
                                    if 'name' in item:
                                        print(f"  • {item.get('name')} ({item.get('type', 'unknown')})")
                                    else:
                                        print(f"  • {item}")
                                if len(output) > 20:
                                    print(f"  ... and {len(output) - 20} more")
                            else:
                                for item in output[:10]:
                                    print(f"  • {item}")
                                if len(output) > 10:
                                    print(f"  ... and {len(output) - 10} more")
                        elif isinstance(output, str):
                            # Multiline strings
                            lines = output.split('\n')
                            for line in lines[:50]:  # First 50 lines
                                print(f"  {line}")
                            if len(lines) > 50:
                                print(f"  ... ({len(lines) - 50} more lines)")
                        else:
                            print(f"  {output}")
                else:
                    print(f"\n❌ Error: {result.get('error')}")
                    
            except KeyboardInterrupt:
                print("\n👋 Goodbye!")
                break
            except Exception as e:
                print(f"❌ Error: {str(e)}")


def main():
    interface = CLIInterface()
    interface.run()


if __name__ == "__main__":
    main()
