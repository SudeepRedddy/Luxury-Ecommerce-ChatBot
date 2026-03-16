import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    APP_NAME: str = "ShopNex - AI E-Commerce Platform"
    APP_VERSION: str = "2.0.0"
    
    # MongoDB
    MONGODB_URI: str = os.getenv("MONGODB_URI", "mongodb://localhost:27017")
    DATABASE_NAME: str = os.getenv("DATABASE_NAME", "shopnex")
    
    # JWT
    JWT_SECRET: str = os.getenv("JWT_SECRET", "shopnex-super-secret-key-change-in-production-2024")
    JWT_ALGORITHM: str = "HS256"
    JWT_EXPIRATION_HOURS: int = 72
    
    # Server
    HOST: str = os.getenv("HOST", "0.0.0.0")
    PORT: int = int(os.getenv("PORT", "8000"))
    
    # Upload
    UPLOAD_DIR: str = os.getenv("UPLOAD_DIR", "uploads")
    MAX_FILE_SIZE: int = 5 * 1024 * 1024  # 5MB
    
    # AI - Groq & ElevenLabs
    GROQ_API_KEY: str = os.getenv("GROQ_API_KEY", "")
    GROQ_MODEL: str = os.getenv("GROQ_MODEL", "llama-3.1-8b-instant")
    ELEVENLABS_API_KEY: str = os.getenv("ELEVENLABS_API_KEY", "")
    
    # Vector Database - ChromaDB
    CHROMADB_PATH: str = os.getenv("CHROMADB_PATH", "./chromadb_data")

settings = Settings()
