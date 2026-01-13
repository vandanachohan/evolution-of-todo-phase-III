"""
Chat API endpoint for the Todo Chatbot
"""
from fastapi import APIRouter, HTTPException, UploadFile, File
from pydantic import BaseModel
from typing import List, Optional
from ...ai import agent
from ...voice_handler import VoiceHandler
from ...language.language_processor import MultilingualProcessor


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


@router.post("/voice/")
async def voice_endpoint(audio: UploadFile = File(...)):
    """
    Voice endpoint that processes audio input and returns text response
    """
    try:
        # Read audio file
        audio_content = await audio.read()
        
        # Process audio to text
        voice_handler = VoiceHandler()
        text = await voice_handler.process_audio_stream(audio_content)
        
        if not text:
            raise HTTPException(status_code=400, detail="Could not recognize speech")
        
        # Process the recognized text with the agent
        todo_agent = agent.TodoAgent()
        response = todo_agent.chat(text)
        todo_agent.cleanup()
        
        return {"transcription": text, "response": response, "success": True}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing voice: {str(e)}")


@router.post("/multilingual/")
async def multilingual_chat_endpoint(request: ChatRequest):
    """
    Multilingual chat endpoint that handles multiple languages including Urdu
    """
    try:
        # Initialize language processor
        lang_processor = MultilingualProcessor()
        
        # Detect language of input
        processed_text, detected_lang = lang_processor.process_input(request.message)
        
        # Initialize the agent
        todo_agent = agent.TodoAgent()
        
        # Process the user message
        response = todo_agent.chat(processed_text)
        
        # Generate response in the detected language
        final_response = lang_processor.generate_response(response, detected_lang)
        
        # Clean up resources
        todo_agent.cleanup()

        return ChatResponse(response=final_response, success=True)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing multilingual chat: {str(e)}")