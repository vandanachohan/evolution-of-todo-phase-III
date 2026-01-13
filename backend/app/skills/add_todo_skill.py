"""
AddTodoSkill for the AI Todo Chatbot
Handles adding new todos
"""
from .base_skill import BaseSkill
from typing import Dict, Any
import logging


class AddTodoSkill(BaseSkill):
    """
    Skill to add a new todo
    """
    
    def __init__(self):
        super().__init__(
            name="add_todo",
            description="Add a new todo to the list"
        )
        self.logger = logging.getLogger(__name__)
    
    async def execute(self, **kwargs) -> Dict[str, Any]:
        """
        Execute the add todo skill
        Expected kwargs: title (required), priority (optional), tags (optional)
        """
        try:
            # Validate required parameters
            required_params = ['title']
            if not self.validate_params(kwargs, required_params):
                return {
                    "success": False,
                    "error": "Missing required parameter: title",
                    "result": None
                }
            
            # Import the todo API client
            from ..todo_api import TodoAPIClient
            api_client = TodoAPIClient()
            
            # Extract parameters
            title = kwargs.get('title')
            priority = kwargs.get('priority', 'medium')
            tags = kwargs.get('tags', [])
            
            # Call the API to create the todo
            result = api_client.create_todo(
                title=title,
                priority=priority,
                tags=tags
            )
            
            if result["success"]:
                return {
                    "success": True,
                    "result": result["todo"],
                    "message": f"Successfully added todo: {title}"
                }
            else:
                return {
                    "success": False,
                    "error": result["error"],
                    "result": None
                }
                
        except Exception as e:
            self.logger.error(f"Error in AddTodoSkill: {str(e)}")
            return {
                "success": False,
                "error": str(e),
                "result": None
            }