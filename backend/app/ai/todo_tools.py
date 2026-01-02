"""
Todo Tools for AI Agent
These tools map to existing Todo API operations
"""
import json
import requests
import os
from typing import Optional, List
from pydantic import BaseModel, Field


class CreateTodoInput(BaseModel):
    title: str = Field(..., description="Title of the todo")
    priority: Optional[str] = Field("medium", description="Priority level: high, medium, or low")
    tags: Optional[List[str]] = Field([], description="List of tags for the todo")


def create_todo(input_data: CreateTodoInput) -> dict:
    """
    Create a new todo using the existing API
    """
    try:
        # Call the existing Phase II API - use environment variable or default
        api_base_url = os.getenv("TODO_API_BASE_URL", "http://localhost:8000")
        api_url = f"{api_base_url}/api/v1/todos/"
        payload = {
            "title": input_data.title,
            "priority": input_data.priority,
            "tags": input_data.tags
        }

        response = requests.post(api_url, json=payload)

        if response.status_code == 200:
            return {"success": True, "todo": response.json(), "message": f"Todo '{input_data.title}' created successfully"}
        else:
            return {"success": False, "error": f"Failed to create todo: {response.text}"}
    except Exception as e:
        return {"success": False, "error": str(e)}


class UpdateTodoInput(BaseModel):
    todo_id: int = Field(..., description="ID of the todo to update")
    title: Optional[str] = Field(None, description="New title for the todo")
    priority: Optional[str] = Field(None, description="New priority: high, medium, or low")
    tags: Optional[List[str]] = Field(None, description="New list of tags for the todo")
    completed: Optional[bool] = Field(None, description="Whether the todo is completed")


def update_todo(input_data: UpdateTodoInput) -> dict:
    """
    Update an existing todo using the existing API
    """
    try:
        # Call the existing Phase II API - use environment variable or default
        api_base_url = os.getenv("TODO_API_BASE_URL", "http://localhost:8000")
        api_url = f"{api_base_url}/api/v1/todos/{input_data.todo_id}"
        payload = {}

        if input_data.title is not None:
            payload["title"] = input_data.title
        if input_data.priority is not None:
            payload["priority"] = input_data.priority
        if input_data.tags is not None:
            payload["tags"] = input_data.tags
        if input_data.completed is not None:
            payload["completed"] = input_data.completed

        response = requests.put(api_url, json=payload)

        if response.status_code == 200:
            return {"success": True, "todo": response.json(), "message": f"Todo ID {input_data.todo_id} updated successfully"}
        else:
            return {"success": False, "error": f"Failed to update todo: {response.text}"}
    except Exception as e:
        return {"success": False, "error": str(e)}


class DeleteTodoInput(BaseModel):
    todo_id: int = Field(..., description="ID of the todo to delete")


def delete_todo(input_data: DeleteTodoInput) -> dict:
    """
    Delete a todo using the existing API
    """
    try:
        # Call the existing Phase II API - use environment variable or default
        api_base_url = os.getenv("TODO_API_BASE_URL", "http://localhost:8000")
        api_url = f"{api_base_url}/api/v1/todos/{input_data.todo_id}"

        response = requests.delete(api_url)

        if response.status_code == 200:
            return {"success": True, "message": f"Todo ID {input_data.todo_id} deleted successfully"}
        else:
            return {"success": False, "error": f"Failed to delete todo: {response.text}"}
    except Exception as e:
        return {"success": False, "error": str(e)}


class CompleteTodoInput(BaseModel):
    todo_id: int = Field(..., description="ID of the todo to mark as complete")


def complete_todo(input_data: CompleteTodoInput) -> dict:
    """
    Mark a todo as complete using the existing API
    """
    try:
        # Call the existing Phase II API - use environment variable or default
        api_base_url = os.getenv("TODO_API_BASE_URL", "http://localhost:8000")
        api_url = f"{api_base_url}/api/v1/todos/{input_data.todo_id}/complete"

        response = requests.patch(api_url)

        if response.status_code == 200:
            todo = response.json()
            status = "completed" if todo.get("completed", False) else "marked as incomplete"
            return {"success": True, "todo": todo, "message": f"Todo ID {input_data.todo_id} {status}"}
        else:
            return {"success": False, "error": f"Failed to update todo completion: {response.text}"}
    except Exception as e:
        return {"success": False, "error": str(e)}


class ListTodosInput(BaseModel):
    completed: Optional[bool] = Field(None, description="Filter by completion status")
    priority: Optional[str] = Field(None, description="Filter by priority: high, medium, or low")
    search: Optional[str] = Field(None, description="Search in title")
    sort: Optional[str] = Field("id", description="Sort by field: id, title, or priority")
    order: Optional[str] = Field("asc", description="Sort order: asc or desc")


def list_todos(input_data: ListTodosInput) -> dict:
    """
    List todos using the existing API
    """
    try:
        # Call the existing Phase II API - use environment variable or default
        api_base_url = os.getenv("TODO_API_BASE_URL", "http://localhost:8000")
        api_url = f"{api_base_url}/api/v1/todos/"

        params = {}
        if input_data.completed is not None:
            params["completed"] = input_data.completed
        if input_data.priority is not None:
            params["priority"] = input_data.priority
        if input_data.search is not None:
            params["search"] = input_data.search
        if input_data.sort is not None:
            params["sort"] = input_data.sort
        if input_data.order is not None:
            params["order"] = input_data.order

        response = requests.get(api_url, params=params)

        if response.status_code == 200:
            todos = response.json()
            return {"success": True, "todos": todos, "count": len(todos), "message": f"Found {len(todos)} todos"}
        else:
            return {"success": False, "error": f"Failed to list todos: {response.text}"}
    except Exception as e:
        return {"success": False, "error": str(e)}