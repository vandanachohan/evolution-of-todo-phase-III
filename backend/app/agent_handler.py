"""
Handles AI agent commands for the Todo Chatbot
Processes natural language requests and maps them to todo operations
"""
import re
from typing import Dict, Any, Optional
from .todo_api import TodoAPIClient


class TodoAgentHandler:
    def __init__(self):
        self.todo_api = TodoAPIClient()
        # Define patterns for different types of requests
        self.patterns = {
            'create': [
                r'add\s+(?:a\s+|an\s+)?(.+?)\s*(?:as\s+(high|medium|low)\s+priority)?',
                r'create\s+(?:a\s+|an\s+)?(.+?)\s*(?:as\s+(high|medium|low)\s+priority)?',
                r'make\s+(?:a\s+|an\s+)?(.+)',
                r'new\s+(.+)',
            ],
            'update': [
                r'update\s+(?:todo\s+)?(\d+)\s+to\s+(.+)',
                r'change\s+(?:todo\s+)?(\d+)\s+to\s+(.+)',
                r'edit\s+(?:todo\s+)?(\d+)\s+to\s+(.+)',
            ],
            'delete': [
                r'delete\s+(?:todo\s+)?(\d+)',
                r'remove\s+(?:todo\s+)?(\d+)',
                r'drop\s+(?:todo\s+)?(\d+)',
            ],
            'complete': [
                r'complete\s+(?:todo\s+)?(\d+)',
                r'mark\s+(?:todo\s+)?(\d+)\s+as\s+complete',
                r'finish\s+(?:todo\s+)?(\d+)',
                r'done\s+(?:todo\s+)?(\d+)',
            ],
            'list': [
                r'list\s+my\s+todos',
                r'show\s+my\s+todos',
                r'what\'?s\s+on\s+my\s+list',
                r'view\s+todos',
                r'all\s+todos',
            ],
            'help': [
                r'help',
                r'what\s+can\s+you\s+do',
                r'commands',
                r'options',
            ]
        }
    
    def handle_request(self, user_message: str) -> Dict[str, Any]:
        """
        Process a user request and determine the appropriate action
        """
        user_message_lower = user_message.lower().strip()
        
        # Check for each pattern type
        for action_type, patterns in self.patterns.items():
            for pattern in patterns:
                match = re.search(pattern, user_message_lower)
                if match:
                    return getattr(self, f'_handle_{action_type}')(match, user_message)
        
        # If no pattern matched, return a default response
        return {
            "success": False,
            "response": "I didn't understand that command. You can ask me to add, update, delete, complete, or list your todos.",
            "action": "unknown"
        }
    
    def _handle_create(self, match: re.Match, original_message: str) -> Dict[str, Any]:
        """
        Handle create todo requests
        """
        try:
            # Extract title and priority from the match
            groups = match.groups()
            title = groups[0].strip() if groups[0] else "Untitled"
            priority = groups[1] if len(groups) > 1 and groups[1] else "medium"
            
            # Create the todo
            result = self.todo_api.create_todo(title=title, priority=priority)
            
            if result["success"]:
                return {
                    "success": True,
                    "response": f"I've added '{title}' to your todo list with {priority} priority.",
                    "action": "create",
                    "todo": result.get("todo")
                }
            else:
                return {
                    "success": False,
                    "response": f"Sorry, I couldn't add that todo: {result.get('error', 'Unknown error')}",
                    "action": "create"
                }
        except Exception as e:
            return {
                "success": False,
                "response": f"Error creating todo: {str(e)}",
                "action": "create"
            }
    
    def _handle_update(self, match: re.Match, original_message: str) -> Dict[str, Any]:
        """
        Handle update todo requests
        """
        try:
            groups = match.groups()
            todo_id = int(groups[0])
            new_title = groups[1].strip()
            
            # Update the todo
            result = self.todo_api.update_todo(todo_id=todo_id, title=new_title)
            
            if result["success"]:
                return {
                    "success": True,
                    "response": f"I've updated todo #{todo_id} to '{new_title}'.",
                    "action": "update",
                    "todo": result.get("todo")
                }
            else:
                return {
                    "success": False,
                    "response": f"Sorry, I couldn't update that todo: {result.get('error', 'Unknown error')}",
                    "action": "update"
                }
        except ValueError:
            return {
                "success": False,
                "response": "Please provide a valid todo ID to update.",
                "action": "update"
            }
        except Exception as e:
            return {
                "success": False,
                "response": f"Error updating todo: {str(e)}",
                "action": "update"
            }
    
    def _handle_delete(self, match: re.Match, original_message: str) -> Dict[str, Any]:
        """
        Handle delete todo requests
        """
        try:
            groups = match.groups()
            todo_id = int(groups[0])
            
            # Delete the todo
            result = self.todo_api.delete_todo(todo_id=todo_id)
            
            if result["success"]:
                return {
                    "success": True,
                    "response": f"I've deleted todo #{todo_id}.",
                    "action": "delete"
                }
            else:
                return {
                    "success": False,
                    "response": f"Sorry, I couldn't delete that todo: {result.get('error', 'Unknown error')}",
                    "action": "delete"
                }
        except ValueError:
            return {
                "success": False,
                "response": "Please provide a valid todo ID to delete.",
                "action": "delete"
            }
        except Exception as e:
            return {
                "success": False,
                "response": f"Error deleting todo: {str(e)}",
                "action": "delete"
            }
    
    def _handle_complete(self, match: re.Match, original_message: str) -> Dict[str, Any]:
        """
        Handle complete todo requests
        """
        try:
            groups = match.groups()
            todo_id = int(groups[0])
            
            # Mark todo as complete
            result = self.todo_api.complete_todo(todo_id=todo_id)
            
            if result["success"]:
                status = "completed" if result.get("todo", {}).get("completed") else "marked as incomplete"
                return {
                    "success": True,
                    "response": f"I've {status} todo #{todo_id}.",
                    "action": "complete",
                    "todo": result.get("todo")
                }
            else:
                return {
                    "success": False,
                    "response": f"Sorry, I couldn't update that todo: {result.get('error', 'Unknown error')}",
                    "action": "complete"
                }
        except ValueError:
            return {
                "success": False,
                "response": "Please provide a valid todo ID to mark as complete.",
                "action": "complete"
            }
        except Exception as e:
            return {
                "success": False,
                "response": f"Error completing todo: {str(e)}",
                "action": "complete"
            }
    
    def _handle_list(self, match: re.Match, original_message: str) -> Dict[str, Any]:
        """
        Handle list todos requests
        """
        try:
            # Get all todos
            result = self.todo_api.list_todos()
            
            if result["success"]:
                todos = result.get("todos", [])
                if not todos:
                    response = "You don't have any todos right now."
                else:
                    response = f"You have {len(todos)} todo{'s' if len(todos) != 1 else ''}:\n"
                    for todo in todos:
                        status = "✓" if todo.get("completed") else "○"
                        response += f"- {status} #{todo.get('id', 'N/A')}: {todo.get('title', 'Untitled')} ({todo.get('priority', 'N/A')})\n"
                
                return {
                    "success": True,
                    "response": response,
                    "action": "list",
                    "todos": todos
                }
            else:
                return {
                    "success": False,
                    "response": f"Sorry, I couldn't retrieve your todos: {result.get('error', 'Unknown error')}",
                    "action": "list"
                }
        except Exception as e:
            return {
                "success": False,
                "response": f"Error listing todos: {str(e)}",
                "action": "list"
            }
    
    def _handle_help(self, match: re.Match, original_message: str) -> Dict[str, Any]:
        """
        Handle help requests
        """
        response = """
        I can help you manage your todos! Here are the commands you can use:
        
        • Add a new todo: "Add buy groceries" or "Create a high priority task"
        • Update a todo: "Update 1 to buy milk and eggs"
        • Delete a todo: "Delete 1" or "Remove todo 1"
        • Mark as complete: "Complete 1" or "Mark 1 as complete"
        • List todos: "Show my todos" or "What's on my list"
        
        Just tell me what you'd like to do with your todos!
        """
        
        return {
            "success": True,
            "response": response,
            "action": "help"
        }