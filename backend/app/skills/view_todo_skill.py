"""
ViewTodoSkill for the AI Todo Chatbot
Handles viewing todos with optional filters
"""
from .base_skill import BaseSkill
from typing import Dict, Any
import logging


class ViewTodoSkill(BaseSkill):
    """
    Skill to view todos with optional filters
    """
    
    def __init__(self):
        super().__init__(
            name="view_todos",
            description="View todos with optional filters"
        )
        self.logger = logging.getLogger(__name__)
    
    async def execute(self, **kwargs) -> Dict[str, Any]:
        """
        Execute the view todos skill
        Expected kwargs: completed (optional), priority (optional), search (optional), sort (optional), order (optional)
        """
        try:
            # Import the todo API client
            from ..todo_api import TodoAPIClient
            api_client = TodoAPIClient()
            
            # Extract parameters
            completed = kwargs.get('completed')
            priority = kwargs.get('priority')
            search = kwargs.get('search')
            sort = kwargs.get('sort', 'id')
            order = kwargs.get('order', 'asc')
            
            # Call the API to list todos
            result = api_client.list_todos(
                completed=completed,
                priority=priority,
                search=search,
                sort=sort,
                order=order
            )
            
            if result["success"]:
                return {
                    "success": True,
                    "result": result["todos"],
                    "count": result["count"],
                    "message": f"Retrieved {result['count']} todos"
                }
            else:
                return {
                    "success": False,
                    "error": result["error"],
                    "result": None
                }
                
        except Exception as e:
            self.logger.error(f"Error in ViewTodoSkill: {str(e)}")
            return {
                "success": False,
                "error": str(e),
                "result": None
            }