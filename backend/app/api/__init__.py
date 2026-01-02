"""
API Router for Phase III Chatbot
"""
from fastapi import APIRouter
from .v1.chat import router as chat_router


# Create main API router
api_router = APIRouter()

# Include chat routes
api_router.include_router(chat_router, prefix="/v1")