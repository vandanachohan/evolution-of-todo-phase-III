"""
Voice API endpoint for the Todo Chatbot
Handles voice input and speech-to-text conversion
"""
from fastapi import APIRouter, HTTPException, UploadFile, File
from pydantic import BaseModel
from typing import Optional
from ..voice_handler import VoiceHandler
from ..ai import agent
from ..language.language_processor import MultilingualProcessor


class VoiceResponse(BaseModel):
    transcription: str
    response: str
    success: bool
    language: Optional[str] = None


router = APIRouter(prefix="/voice", tags=["voice"])


@router.post("/", response_model=VoiceResponse)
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
        
        # Detect language of the recognized text
        lang_processor = MultilingualProcessor()
        processed_text, detected_lang = lang_processor.process_input(text)
        
        # Process the recognized text with the agent
        todo_agent = agent.TodoAgent()
        response = todo_agent.chat(processed_text)
        todo_agent.cleanup()
        
        # Generate response in the detected language
        final_response = lang_processor.generate_response(response, detected_lang)
        
        return VoiceResponse(
            transcription=text,
            response=final_response,
            success=True,
            language=detected_lang.value
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing voice: {str(e)}")