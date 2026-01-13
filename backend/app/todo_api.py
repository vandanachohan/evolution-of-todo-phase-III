"""
API wrapper to connect chatbot with Phase II backend
Handles all communication with the todo API
"""
import os
import requests
from typing import Dict, Any, Optional, List
from urllib.parse import urljoin


class TodoAPIClient:
    def __init__(self):
        # Use the Phase II API base URL from environment or default to localhost
        self.base_url = os.getenv("TODO_API_BASE_URL", "http://localhost:8000/api/v1")
        
        # Headers for API requests
        self.headers = {
            "Content-Type": "application/json"
        }
    
    def _make_request(self, method: str, endpoint: str, data: Optional[Dict] = None, params: Optional[Dict] = None) -> Dict[str, Any]:
        """
        Make a request to the todo API
        """
        try:
            url = urljoin(self.base_url, endpoint)
            
            response = requests.request(
                method=method,
                url=url,
                headers=self.headers,
                json=data,
                params=params
            )
            
            if response.status_code in [200, 201]:
                return {
                    "success": True,
                    "data": response.json(),
                    "status_code": response.status_code
                }
            else:
                return {
                    "success": False,
                    "error": f"HTTP {response.status_code}: {response.text}",
                    "status_code": response.status_code
                }
        except requests.exceptions.RequestException as e:
            return {
                "success": False,
                "error": f"Request failed: {str(e)}",
                "status_code": None
            }
        except Exception as e:
            return {
                "success": False,
                "error": f"Unexpected error: {str(e)}",
                "status_code": None
            }
    
    def list_todos(self, 
                   completed: Optional[bool] = None, 
                   priority: Optional[str] = None, 
                   search: Optional[str] = None, 
                   sort: Optional[str] = "id", 
                   order: Optional[str] = "asc") -> Dict[str, Any]:
        """
        Get all todos with optional filters
        """
        params = {}
        if completed is not None:
            params["completed"] = completed
        if priority:
            params["priority"] = priority
        if search:
            params["search"] = search
        if sort:
            params["sort"] = sort
        if order:
            params["order"] = order
        
        result = self._make_request("GET", "/todos/", params=params)
        
        if result["success"]:
            return {
                "success": True,
                "todos": result["data"],
                "count": len(result["data"])
            }
        else:
            return {
                "success": False,
                "error": result["error"]
            }
    
    def get_todo(self, todo_id: int) -> Dict[str, Any]:
        """
        Get a specific todo by ID
        """
        result = self._make_request("GET", f"/todos/{todo_id}")
        
        if result["success"]:
            return {
                "success": True,
                "todo": result["data"]
            }
        else:
            return {
                "success": False,
                "error": result["error"]
            }
    
    def create_todo(self, title: str, priority: str = "medium", tags: Optional[List[str]] = None) -> Dict[str, Any]:
        """
        Create a new todo
        """
        if tags is None:
            tags = []
        
        data = {
            "title": title,
            "priority": priority,
            "tags": tags
        }
        
        result = self._make_request("POST", "/todos/", data=data)
        
        if result["success"]:
            return {
                "success": True,
                "todo": result["data"]
            }
        else:
            return {
                "success": False,
                "error": result["error"]
            }
    
    def update_todo(self, todo_id: int, title: Optional[str] = None, 
                    priority: Optional[str] = None, tags: Optional[List[str]] = None, 
                    completed: Optional[bool] = None) -> Dict[str, Any]:
        """
        Update an existing todo
        """
        data = {}
        if title is not None:
            data["title"] = title
        if priority is not None:
            data["priority"] = priority
        if tags is not None:
            data["tags"] = tags
        if completed is not None:
            data["completed"] = completed
        
        result = self._make_request("PUT", f"/todos/{todo_id}", data=data)
        
        if result["success"]:
            return {
                "success": True,
                "todo": result["data"]
            }
        else:
            return {
                "success": False,
                "error": result["error"]
            }
    
    def delete_todo(self, todo_id: int) -> Dict[str, Any]:
        """
        Delete a todo
        """
        result = self._make_request("DELETE", f"/todos/{todo_id}")
        
        if result["success"]:
            return {
                "success": True,
                "message": f"Todo {todo_id} deleted successfully"
            }
        else:
            return {
                "success": False,
                "error": result["error"]
            }
    
    def complete_todo(self, todo_id: int) -> Dict[str, Any]:
        """
        Mark a todo as complete/incomplete
        """
        result = self._make_request("PATCH", f"/todos/{todo_id}/complete")
        
        if result["success"]:
            todo = result["data"]
            status = "completed" if todo.get("completed") else "marked as incomplete"
            return {
                "success": True,
                "todo": todo,
                "message": f"Todo {todo_id} {status}"
            }
        else:
            return {
                "success": False,
                "error": result["error"]
            }
    
    def health_check(self) -> bool:
        """
        Check if the API is reachable
        """
        try:
            response = requests.get(urljoin(self.base_url, "/todos/"), timeout=5)
            return response.status_code == 200
        except:
            return False