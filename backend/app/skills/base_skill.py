"""
Base Skill class for the AI Todo Chatbot
Defines the interface for all skills
"""
from abc import ABC, abstractmethod
from typing import Dict, Any, Optional


class BaseSkill(ABC):
    """
    Abstract base class for all skills
    """
    
    def __init__(self, name: str, description: str):
        self.name = name
        self.description = description
    
    @abstractmethod
    async def execute(self, **kwargs) -> Dict[str, Any]:
        """
        Execute the skill with given parameters
        """
        pass
    
    def validate_params(self, params: Dict[str, Any], required_params: list) -> bool:
        """
        Validate that required parameters are present
        """
        for param in required_params:
            if param not in params:
                return False
        return True