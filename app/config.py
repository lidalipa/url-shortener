import os
from pydantic import BaseSettings

class Settings(BaseSettings):
    redis_url: str = os.getenv("REDIS_URL", "redis://localhost:6379")
    base_url: str = os.getenv("BASE_URL", "http://localhost:8000")
    url_length: int = 6
    
    class Config:
        env_file = ".env"

settings = Settings()