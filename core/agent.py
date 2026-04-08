"""Main agent orchestrator"""

from typing import Dict, Any, List
from brain.intent_classifier import IntentClassifier
from brain.planner import Planner
from brain.coder import Coder


class Agent:
    def __init__(self, router, registry):
        self.router = router
        self.registry = registry
        self.intent_classifier = IntentClassifier(router)
        self.planner = Planner(router)
        self.coder = Coder(router)
        self.context = []
        
    def run(self, user_input: str) -> Dict[str, Any]:
        """
        Main execution flow:
        1. Classify intent (fast)
        2. Create plan (medium)
        3. Execute tools
        4. Return results
        """
        print(f"\n🤔 Processing: {user_input}")
        
        # Step 1: Classify intent (fast model)
        print("⚡ Classifying intent...")
        intent_result = self.intent_classifier.classify(user_input)
        intent = intent_result.get("intent", "general")
        print(f"📋 Intent: {intent} (confidence: {intent_result.get('confidence', 0):.2f})")
        
        # Step 2: Create execution plan
        print("🧠 Creating plan...")
        plan = self.planner.create_plan(
            user_input,
            intent,
            self.registry
        )
        print(f"📝 Plan: {plan.get('reasoning', 'No reasoning provided')}")
        
        # Show plan steps for debugging
        for i, step in enumerate(plan.get("steps", []), 1):
            print(f"     Step {i}: {step.get('tool')}({step.get('parameters', {})}) - {step.get('action', '')}")
        
        # Step 3: Execute plan
        results = []
        steps = plan.get("steps", [])
        
        if not steps:
            return {
                "success": False,
                "error": "No execution steps generated",
                "intent": intent
            }
        
        print(f"\n⚙️  Executing {len(steps)} step(s)...")
        for i, step in enumerate(steps, 1):
            tool_name = step.get("tool")
            action = step.get("action", "")
            params = step.get("parameters", {})
            
            print(f"  [{i}/{len(steps)}] {tool_name} with params: {params}")
            
            # Validate tool exists
            if not self.registry.get(tool_name):
                result = f"❌ Tool '{tool_name}' not found. Available: {', '.join(self.registry.list_tools())}"
                print(f"      {result}")
            # Special handling for coding tasks
            elif intent == "coding" and tool_name == "code_generator":
                result = self.coder.generate_code(user_input)
                print(f"      ✓ Generated code")
            else:
                result = self.registry.execute(tool_name, **params)
                # Show preview of result
                if isinstance(result, str) and len(result) > 100:
                    print(f"      ✓ Result: {result[:100]}...")
                elif isinstance(result, (list, dict)):
                    print(f"      ✓ Result: {type(result).__name__} with {len(result)} items")
                else:
                    print(f"      ✓ Result: {result}")
            
            results.append({
                "step": i,
                "tool": tool_name,
                "action": action,
                "result": result,
                "parameters_used": params
            })
        
        print("✅ Execution complete\n")
        
        return {
            "success": True,
            "intent": intent,
            "plan": plan,
            "results": results
        }
    
    def add_context(self, key: str, value: Any):
        """Add context for future requests"""
        self.context.append({"key": key, "value": value})
