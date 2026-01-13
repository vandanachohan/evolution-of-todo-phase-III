"""
Core chatbot logic for the AI Todo Chatbot
Integrates with OpenAI API and handles natural language processing
"""
import os
from typing import Dict, Any, Optional
from openai import OpenAI
from .agent_handler import TodoAgentHandler
from .todo_api import TodoAPIClient


class TodoChatbot:
    def __init__(self):
        # Initialize OpenAI client
        openai_api_key = os.getenv("OPENAI_API_KEY")
        if not openai_api_key:
            raise ValueError("OPENAI_API_KEY must be set in environment variables")
        
        self.client = OpenAI(api_key=openai_api_key)
        self.agent_handler = TodoAgentHandler()
        self.todo_api = TodoAPIClient()
        
        # Define the system prompt for the chatbot
        self.system_prompt = """
        You are an AI assistant that helps users manage their todo list.
        You can help users add, update, delete, mark as complete, and list todos.
        Always respond in a friendly and helpful manner.
        If a user wants to perform a todo operation, use the appropriate functions.
        """
    
    def process_message(self, user_message: str, conversation_history: Optional[list] = None) -> Dict[str, Any]:
        """
        Process a user message and return an appropriate response
        """
        try:
            # Prepare messages for the chat completion
            messages = [{"role": "system", "content": self.system_prompt}]
            
            # Add conversation history if provided
            if conversation_history:
                messages.extend(conversation_history)
            
            # Add the current user message
            messages.append({"role": "user", "content": user_message})
            
            # Get response from OpenAI
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=messages,
                temperature=0.7,
                max_tokens=500
            )
            
            bot_response = response.choices[0].message.content
            
            return {
                "success": True,
                "response": bot_response,
                "conversation_history": messages + [{"role": "assistant", "content": bot_response}]
            }
            
        except Exception as e:
            return {
                "success": False,
                "response": f"Sorry, I encountered an error: {str(e)}",
                "error": str(e)
            }
    
    def chat_with_agents(self, user_message: str) -> Dict[str, Any]:
        """
        Process a user message using the agent handler for todo-specific operations
        """
        return self.agent_handler.handle_request(user_message)