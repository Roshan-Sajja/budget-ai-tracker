from pydantic_settings import BaseSettings
from typing import List

class Settings(BaseSettings):

    #App 
    PROJECT_NAME: str = "Budget AI Tracker"
    VERSION: str = "0.1.0"
    API_V1_STR: str = "/api/v1"

    #Database
    DATABASE_URL: str 

    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    OPEN_AI_API_KEY: str

    ALLOWED_ORIGINS: str = "http://localhost:5173"

    DEBUG: bool = True
    ENVIRONMENT: str = "development"

    @property
    def cors_origins(self) -> List[str]:
        return [origin.strip() for origin in self.ALLOWED_ORIGINS.split(",")]
    
    class Config:
        env_file = ".env"
        case_sensitive = True

settings = Settings()