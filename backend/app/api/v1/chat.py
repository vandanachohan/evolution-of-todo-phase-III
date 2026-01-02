"""
Chat API endpoint for the Todo Chatbot
"""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from ...ai import agent


class ChatRequest(BaseModel):
    message: str


class ChatResponse(BaseModel):
    response: str
    success: bool


router = APIRouter(prefix="/chat", tags=["chat"])


@router.post("/", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    """
    Chat endpoint that processes user messages using the AI agent
    """
    try:
        # Initialize the agent
        todo_agent = agent.TodoAgent()
        
        # Process the user message
        response = todo_agent.chat(request.message)
        
        # Clean up resources
        todo_agent.cleanup()
        
        return ChatResponse(response=response, success=True)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing chat: {str(e)}")