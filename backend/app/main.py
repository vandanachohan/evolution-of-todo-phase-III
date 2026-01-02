"""
Main application for Phase III AI Chatbot
Extends Phase II backend with chat functionality
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .api import api_router
import sys
import os
# Add Phase II backend to path to import database module
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "Phase II", "todo-app", "backend"))
from app.database import create_db_and_tables  # Import from Phase II
import uvicorn
import os


# Create FastAPI app instance
app = FastAPI(
    title="Todo AI Chatbot API",
    description="AI-powered Todo Chatbot API built with FastAPI and OpenAI",
    version="1.0.0"
)

# Add CORS middleware to allow requests from frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with your frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routes
app.include_router(api_router, prefix="/api")

# Include Phase II routes to maintain compatibility
# We'll import from the original Phase II backend to maintain compatibility
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "Phase II", "todo-app", "backend"))

from app.api.v1.routes import todos  # Import from Phase II backend
app.include_router(todos.router, prefix="/api/v1")

# Also include the original Phase II models to ensure compatibility
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "Phase II", "todo-app", "backend"))

# Create database tables on startup
@app.on_event("startup")
def on_startup():
    create_db_and_tables()

# Health check endpoint
@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.get("/")
def root():
    return {"message": "Todo AI Chatbot API is running!"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=int(os.getenv("PORT", 8000)))