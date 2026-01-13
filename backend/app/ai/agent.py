"""
AI Agent for Todo Chatbot
Uses OpenAI Assistant API with custom tools and skills framework
"""
import os
from typing import List, Dict, Any
from openai import OpenAI
from ..config.settings import settings
from ..skills.skill_registry import skill_registry
from ..language.language_processor import MultilingualProcessor


class TodoAgent:
    def __init__(self):
        # Initialize OpenAI client using settings
        openai_api_key = settings.OPENAI_API_KEY or os.getenv("OPENAI_API_KEY")
        if not openai_api_key:
            raise ValueError("OPENAI_API_KEY must be set in environment variables or settings")

        self.client = OpenAI(api_key=openai_api_key)
        self.lang_processor = MultilingualProcessor()

        # Create assistant with tools
        self.assistant = self.client.beta.assistants.create(
            name="Todo Assistant",
            description="An AI assistant that helps manage todos using reusable skills",
            model="gpt-4-turbo",  # Using a capable model
            tools=[
                {
                    "type": "function",
                    "function": {
                        "name": "add_todo_skill",
                        "description": "Add a new todo using the skills framework",
                        "parameters": {
                            "type": "object",
                            "properties": {
                                "title": {"type": "string", "description": "Title of the todo"},
                                "priority": {"type": "string", "enum": ["high", "medium", "low"], "description": "Priority level"},
                                "tags": {"type": "array", "items": {"type": "string"}, "description": "List of tags"}
                            },
                            "required": ["title"]
                        }
                    }
                },
                {
                    "type": "function",
                    "function": {
                        "name": "update_todo_skill",
                        "description": "Update an existing todo using the skills framework",
                        "parameters": {
                            "type": "object",
                            "properties": {
                                "todo_id": {"type": "integer", "description": "ID of the todo to update"},
                                "title": {"type": "string", "description": "New title for the todo"},
                                "priority": {"type": "string", "enum": ["high", "medium", "low"], "description": "New priority level"},
                                "tags": {"type": "array", "items": {"type": "string"}, "description": "New list of tags"},
                                "completed": {"type": "boolean", "description": "Whether the todo is completed"}
                            },
                            "required": ["todo_id"]
                        }
                    }
                },
                {
                    "type": "function",
                    "function": {
                        "name": "delete_todo_skill",
                        "description": "Delete a todo using the skills framework",
                        "parameters": {
                            "type": "object",
                            "properties": {
                                "todo_id": {"type": "integer", "description": "ID of the todo to delete"}
                            },
                            "required": ["todo_id"]
                        }
                    }
                },
                {
                    "type": "function",
                    "function": {
                        "name": "view_todos_skill",
                        "description": "List todos with optional filters using the skills framework",
                        "parameters": {
                            "type": "object",
                            "properties": {
                                "completed": {"type": "boolean", "description": "Filter by completion status"},
                                "priority": {"type": "string", "enum": ["high", "medium", "low"], "description": "Filter by priority"},
                                "search": {"type": "string", "description": "Search in title"},
                                "sort": {"type": "string", "enum": ["id", "title", "priority"], "description": "Sort by field"},
                                "order": {"type": "string", "enum": ["asc", "desc"], "description": "Sort order"}
                            }
                        }
                    }
                }
            ]
        )

    def chat(self, user_message: str) -> str:
        """
        Process a user message and return an AI response using skills framework
        """
        try:
            # Detect language of the input message
            processed_text, detected_lang = self.lang_processor.process_input(user_message)
            
            # Create a thread for this conversation
            thread = self.client.beta.threads.create(
                messages=[
                    {
                        "role": "user",
                        "content": processed_text
                    }
                ]
            )

            # Run the assistant
            run = self.client.beta.threads.runs.create(
                thread_id=thread.id,
                assistant_id=self.assistant.id
            )

            # Wait for the run to complete
            import time
            while run.status in ["queued", "in_progress"]:
                time.sleep(0.5)
                run = self.client.beta.threads.runs.retrieve(
                    thread_id=thread.id,
                    run_id=run.id
                )

            # Handle tool calls if needed
            if run.status == "requires_action" and run.required_action:
                tool_calls = run.required_action.submit_tool_outputs.tool_calls

                # Process each tool call using the skills framework
                tool_outputs = []
                for tool_call in tool_calls:
                    function_name = tool_call.function.name
                    function_args = eval(tool_call.function.arguments)

                    # Execute the appropriate skill based on the tool name
                    if function_name == "add_todo_skill":
                        # Execute the skill synchronously
                        skill_result = skill_registry.execute_skill_sync(
                            "add_todo",
                            **function_args
                        )
                        output = str(skill_result.get("result", "Operation completed"))
                        tool_outputs.append({
                            "tool_call_id": tool_call.id,
                            "output": output
                        })
                    elif function_name == "update_todo_skill":
                        skill_result = skill_registry.execute_skill_sync(
                            "update_todo",
                            **function_args
                        )
                        output = str(skill_result.get("result", "Operation completed"))
                        tool_outputs.append({
                            "tool_call_id": tool_call.id,
                            "output": output
                        })
                    elif function_name == "delete_todo_skill":
                        skill_result = skill_registry.execute_skill_sync(
                            "delete_todo",
                            **function_args
                        )
                        output = str(skill_result.get("result", "Operation completed"))
                        tool_outputs.append({
                            "tool_call_id": tool_call.id,
                            "output": output
                        })
                    elif function_name == "view_todos_skill":
                        skill_result = skill_registry.execute_skill_sync(
                            "view_todos",
                            **function_args
                        )
                        output = str(skill_result.get("result", "Operation completed"))
                        tool_outputs.append({
                            "tool_call_id": tool_call.id,
                            "output": output
                        })

                # Submit tool outputs back to the assistant
                run = self.client.beta.threads.runs.submit_tool_outputs(
                    thread_id=thread.id,
                    run_id=run.id,
                    tool_outputs=tool_outputs
                )

                # Wait for the run to complete again
                while run.status in ["queued", "in_progress"]:
                    time.sleep(0.5)
                    run = self.client.beta.threads.runs.retrieve(
                        thread_id=thread.id,
                        run_id=run.id
                    )

            # Get the messages from the thread
            messages = self.client.beta.threads.messages.list(
                thread_id=thread.id,
                order="asc"
            )

            # Extract the assistant's response
            for message in messages.data:
                if message.role == "assistant":
                    # Get the content of the message
                    content = ""
                    for item in message.content:
                        if item.type == "text":
                            content += item.text.value
                    # Generate response in the detected language
                    return self.lang_processor.generate_response(content, detected_lang)

            return "I couldn't process your request. Please try again."

        except Exception as e:
            return f"An error occurred: {str(e)}"

    def cleanup(self):
        """
        Clean up resources (delete assistant and thread if needed)
        """
        try:
            # Note: In a real implementation, you might want to delete assistants
            # that are no longer needed, but for this implementation we'll keep it simple
            pass
        except Exception:
            pass