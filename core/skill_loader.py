"""Dynamic skill loader"""

import importlib
import os
from pathlib import Path


class SkillLoader:
    def __init__(self, registry):
        self.registry = registry
        self.skills_dir = Path(__file__).parent.parent / "skills"
        
    def load_all_skills(self):
        """Load all skills from skills directory"""
        loaded = []
        
        for skill_dir in self.skills_dir.iterdir():
            if skill_dir.is_dir() and not skill_dir.name.startswith("_"):
                skill_file = skill_dir / "skill.py"
                if skill_file.exists():
                    skill_name = skill_dir.name
                    try:
                        self._load_skill(skill_name)
                        loaded.append(skill_name)
                    except Exception as e:
                        print(f"Failed to load skill '{skill_name}': {e}")
        
        return loaded
    
    def _load_skill(self, skill_name: str):
        """Load a single skill module"""
        module_path = f"skills.{skill_name}.skill"
        module = importlib.import_module(module_path)
        
        if hasattr(module, 'register'):
            module.register(self.registry)
