"""
UpdateTodoSkill for the AI Todo Chatbot
Handles updating existing todos
"""
from .base_skill import BaseSkill
from typing import Dict, Any
import logging


class UpdateTodoSkill(BaseSkill):
    """
    Skill to update an existing todo
    """
    
    def __init__(self):
        super().__init__(
            name="update_todo",
            description="Update an existing todo"
        )
        self.logger = logging.getLogger(__name__)
    
    async def execute(self, **kwargs) -> Dict[str, Any]:
        """
        Execute the update todo skill
        Expected kwargs: todo_id (required), title (optional), priority (optional), tags (optional), completed (optional)
        """
        try:
            # Validate required parameters
            required_params = ['todo_id']
            if not self.validate_params(kwargs, required_params):
                return {
                    "success": False,
                    "error": "Missing required parameter: todo_id",
                    "result": None
                }
            
            # Import the todo API client
            from ..todo_api import TodoAPIClient
            api_client = TodoAPIClient()
            
            # Extract parameters
            todo_id = kwargs.get('todo_id')
            title = kwargs.get('title')
            priority = kwargs.get('priority')
            tags = kwargs.get('tags')
            completed = kwargs.get('completed')
            
            # Call the API to update the todo
            result = api_client.update_todo(
                todo_id=todo_id,
                title=title,
                priority=priority,
                tags=tags,
                completed=completed
            )
            
            if result["success"]:
                return {
                    "success": True,
                    "result": result["todo"],
                    "message": f"Successfully updated todo #{todo_id}"
                }
            else:
                return {
                    "success": False,
                    "error": result["error"],
                    "result": None
                }
                
        except Exception as e:
            self.logger.error(f"Error in UpdateTodoSkill: {str(e)}")
            return {
                "success": False,
                "error": str(e),
                "result": None
            }