import os
from langsmith import Client
from app.config import settings

def setup_langsmith():
    """Configure LangSmith tracing"""
    if settings.langsmith_api_key and settings.langsmith_tracing:
        os.environ["LANGCHAIN_TRACING_V2"] = "true"
        os.environ["LANGCHAIN_API_KEY"] = settings.langsmith_api_key
        os.environ["LANGCHAIN_PROJECT"] = settings.langsmith_project
        
        # Initialize LangSmith client
        client = Client(api_key=settings.langsmith_api_key)
        return client
    return None

langsmith_client = setup_langsmith()