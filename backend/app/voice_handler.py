"""
Voice Handler for AI Todo Chatbot
Handles speech-to-text conversion and voice commands
"""
import asyncio
import logging
from typing import Dict, Any, Optional
from fastapi import WebSocket, WebSocketDisconnect
import speech_recognition as sr
from pydub import AudioSegment
import io


class VoiceHandler:
    """
    Handles voice input and converts to text
    """
    
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        
        # Set energy threshold for silence detection
        self.recognizer.energy_threshold = 4000
        
        # Calibrate for ambient noise
        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source)
        
        self.logger = logging.getLogger(__name__)
    
    def listen_for_speech(self, timeout: int = 5) -> Optional[str]:
        """
        Listen for speech and convert to text
        """
        try:
            with self.microphone as source:
                self.logger.info("Listening for speech...")
                audio = self.recognizer.listen(source, timeout=timeout)
            
            # Use Google's speech recognition (requires internet)
            text = self.recognizer.recognize_google(audio)
            self.logger.info(f"Recognized speech: {text}")
            return text
            
        except sr.WaitTimeoutError:
            self.logger.warning("Timeout: No speech detected")
            return None
        except sr.UnknownValueError:
            self.logger.warning("Could not understand audio")
            return None
        except sr.RequestError as e:
            self.logger.error(f"Could not request results from speech recognition service; {e}")
            return None
        except Exception as e:
            self.logger.error(f"Error in speech recognition: {e}")
            return None
    
    async def process_audio_stream(self, audio_data: bytes) -> Optional[str]:
        """
        Process audio stream data and convert to text
        """
        try:
            # Convert audio bytes to AudioSegment
            audio_segment = AudioSegment.from_raw(
                io.BytesIO(audio_data),
                sample_width=2,
                frame_rate=44100,
                channels=1
            )
            
            # Export to WAV format for recognition
            wav_buffer = io.BytesIO()
            audio_segment.export(wav_buffer, format="wav")
            wav_buffer.seek(0)
            
            # Create AudioData object
            audio = sr.AudioData(wav_buffer.read(), 44100, 2)
            
            # Recognize speech
            text = self.recognizer.recognize_google(audio)
            self.logger.info(f"Recognized speech from audio stream: {text}")
            return text
            
        except Exception as e:
            self.logger.error(f"Error processing audio stream: {e}")
            return None


class WebSocketVoiceHandler:
    """
    WebSocket-based voice handler for real-time voice commands
    """
    
    def __init__(self):
        self.voice_handler = VoiceHandler()
        self.logger = logging.getLogger(__name__)
    
    async def handle_voice_websocket(self, websocket: WebSocket):
        """
        Handle voice commands via WebSocket connection
        """
        await websocket.accept()
        
        try:
            while True:
                # Receive audio data from frontend
                data = await websocket.receive_bytes()
                
                # Process the audio and convert to text
                text = await self.voice_handler.process_audio_stream(data)
                
                if text:
                    # Send the recognized text back to frontend
                    await websocket.send_text(text)
                else:
                    # Send an error message if speech wasn't recognized
                    await websocket.send_text("ERROR: Could not recognize speech")
                    
        except WebSocketDisconnect:
            self.logger.info("WebSocket disconnected")
        except Exception as e:
            self.logger.error(f"Error in WebSocket voice handler: {e}")
            await websocket.close()