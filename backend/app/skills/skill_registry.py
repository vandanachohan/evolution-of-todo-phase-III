"""
Skill Registry for the AI Todo Chatbot
Manages all available skills
"""
from typing import Dict, Type, Union
from .base_skill import BaseSkill
from .add_todo_skill import AddTodoSkill
from .update_todo_skill import UpdateTodoSkill
from .delete_todo_skill import DeleteTodoSkill
from .view_todo_skill import ViewTodoSkill
import asyncio
import nest_asyncio


# Apply nest_asyncio to handle nested event loops
nest_asyncio.apply()


class SkillRegistry:
    """
    Registry to manage all available skills
    """
    
    def __init__(self):
        self.skills: Dict[str, BaseSkill] = {}
        self.skill_types: Dict[str, Type[BaseSkill]] = {}
        
        # Register all available skills
        self._register_default_skills()
    
    def _register_default_skills(self):
        """
        Register default skills
        """
        default_skills = [
            AddTodoSkill,
            UpdateTodoSkill,
            DeleteTodoSkill,
            ViewTodoSkill
        ]
        
        for skill_class in default_skills:
            skill_instance = skill_class()
            self.register_skill(skill_instance.name, skill_instance)
            self.skill_types[skill_instance.name] = skill_class
    
    def register_skill(self, name: str, skill: BaseSkill):
        """
        Register a new skill
        """
        self.skills[name] = skill
    
    def get_skill(self, name: str) -> Union[BaseSkill, None]:
        """
        Get a skill by name
        """
        return self.skills.get(name)
    
    def get_skill_names(self) -> list:
        """
        Get all registered skill names
        """
        return list(self.skills.keys())
    
    def execute_skill_sync(self, name: str, **kwargs) -> dict:
        """
        Execute a skill by name synchronously
        """
        skill = self.get_skill(name)
        if skill:
            # Run the async execute method synchronously
            try:
                coro = skill.execute(**kwargs)
                # Use asyncio.run to execute the coroutine
                result = asyncio.run(coro)
                return result
            except Exception as e:
                return {
                    "success": False,
                    "error": str(e),
                    "result": None
                }
        else:
            return {
                "success": False,
                "error": f"Skill '{name}' not found",
                "result": None
            }
    
    def execute_skill(self, name: str, **kwargs) -> dict:
        """
        Alias for execute_skill_sync for backward compatibility
        """
        return self.execute_skill_sync(name, **kwargs)


# Global skill registry instance
skill_registry = SkillRegistry()