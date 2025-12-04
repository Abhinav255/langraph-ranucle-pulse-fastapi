from pydantic_settings import BaseSettings
from typing import List, Optional

class Settings(BaseSettings):
    mongodb_uri: str
    secret_key: str
    jwt_algorithm: str = "HS256"
    jwt_exp_minutes: int = 60
    openai_api_key: str
    cors_origins: str = "http://localhost:3000"
    
    # LangSmith Configuration
    langsmith_api_key: Optional[str] = None
    langsmith_project: str = "hrms-chatbot"
    langsmith_tracing: bool = True
    
    # LangGraph Studio Configuration
    langgraph_studio_port: int = 8123
    langgraph_studio_host: str = "localhost"
    
    @property
    def cors_origins_list(self) -> List[str]:
        return [origin.strip() for origin in self.cors_origins.split(",")]
    
    class Config:
        env_file = ".env"

settings = Settings()