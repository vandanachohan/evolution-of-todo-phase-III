"""
Cloud Configuration for AI Todo Chatbot
Configuration for cloud-native deployment
"""
import os
from typing import Optional


class CloudConfig:
    """
    Configuration class for cloud deployment
    """
    
    # API Configuration
    API_BASE_URL: str = os.getenv("TODO_API_BASE_URL", "http://localhost:8000/api/v1")
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    
    # Database Configuration
    DATABASE_URL: str = os.getenv("DATABASE_URL", "")
    DATABASE_POOL_SIZE: int = int(os.getenv("DATABASE_POOL_SIZE", "5"))
    
    # Service Configuration
    SERVICE_NAME: str = os.getenv("SERVICE_NAME", "todo-chatbot-service")
    ENVIRONMENT: str = os.getenv("ENVIRONMENT", "development")
    DEBUG: bool = os.getenv("DEBUG", "False").lower() == "true"
    
    # Cloud Provider Configuration
    CLOUD_PROVIDER: str = os.getenv("CLOUD_PROVIDER", "aws")  # aws, gcp, azure
    REGION: str = os.getenv("REGION", "us-east-1")
    
    # Container Configuration
    MAX_WORKERS: int = int(os.getenv("MAX_WORKERS", "1"))
    TIMEOUT: int = int(os.getenv("TIMEOUT", "30"))
    
    # Feature Flags
    ENABLE_VOICE_COMMANDS: bool = os.getenv("ENABLE_VOICE_COMMANDS", "True").lower() == "true"
    ENABLE_MULTI_LANGUAGE: bool = os.getenv("ENABLE_MULTI_LANGUAGE", "True").lower() == "true"
    ENABLE_SKILLS_FRAMEWORK: bool = os.getenv("ENABLE_SKILLS_FRAMEWORK", "True").lower() == "true"
    
    @classmethod
    def validate(cls) -> bool:
        """
        Validate that required configuration is present
        """
        required_vars = ["OPENAI_API_KEY"]
        missing_vars = []
        
        for var in required_vars:
            if not getattr(cls, var):
                missing_vars.append(var)
        
        if missing_vars:
            print(f"Warning: Missing required environment variables: {', '.join(missing_vars)}")
            return False
        
        return True
    
    @classmethod
    def get_database_config(cls) -> dict:
        """
        Get database configuration
        """
        return {
            "url": cls.DATABASE_URL,
            "pool_size": cls.DATABASE_POOL_SIZE
        }
    
    @classmethod
    def get_service_info(cls) -> dict:
        """
        Get service information
        """
        return {
            "name": cls.SERVICE_NAME,
            "environment": cls.ENVIRONMENT,
            "debug": cls.DEBUG,
            "cloud_provider": cls.CLOUD_PROVIDER,
            "region": cls.REGION
        }