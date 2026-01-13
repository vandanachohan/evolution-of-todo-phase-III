"""
DeleteTodoSkill for the AI Todo Chatbot
Handles deleting existing todos
"""
from .base_skill import BaseSkill
from typing import Dict, Any
import logging


class DeleteTodoSkill(BaseSkill):
    """
    Skill to delete an existing todo
    """
    
    def __init__(self):
        super().__init__(
            name="delete_todo",
            description="Delete an existing todo"
        )
        self.logger = logging.getLogger(__name__)
    
    async def execute(self, **kwargs) -> Dict[str, Any]:
        """
        Execute the delete todo skill
        Expected kwargs: todo_id (required)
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
            
            # Call the API to delete the todo
            result = api_client.delete_todo(todo_id=todo_id)
            
            if result["success"]:
                return {
                    "success": True,
                    "result": {"deleted_id": todo_id},
                    "message": f"Successfully deleted todo #{todo_id}"
                }
            else:
                return {
                    "success": False,
                    "error": result["error"],
                    "result": None
                }
                
        except Exception as e:
            self.logger.error(f"Error in DeleteTodoSkill: {str(e)}")
            return {
                "success": False,
                "error": str(e),
                "result": None
            }