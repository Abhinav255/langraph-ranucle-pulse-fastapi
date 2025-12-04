#!/usr/bin/env python3
"""
LangGraph Studio startup script for HRMS Chatbot
"""
import subprocess
import sys
import os
from app.config import settings

def start_langgraph_studio():
    """Start LangGraph Studio with proper configuration"""
    try:
        # Set environment variables
        env = os.environ.copy()
        if settings.langsmith_api_key:
            env["LANGSMITH_API_KEY"] = settings.langsmith_api_key
            env["LANGCHAIN_TRACING_V2"] = "true"
            env["LANGCHAIN_PROJECT"] = settings.langsmith_project
        
        # Start LangGraph Studio using dev command
        cmd = [
            "langgraph", "dev",
            "--host", settings.langgraph_studio_host,
            "--port", str(settings.langgraph_studio_port)
        ]
        
        print(f"Starting LangGraph Studio on {settings.langgraph_studio_host}:{settings.langgraph_studio_port}")
        print(f"LangSmith tracing: {'enabled' if settings.langsmith_api_key else 'disabled'}")
        
        subprocess.run(cmd, env=env, check=True)
        
    except subprocess.CalledProcessError as e:
        print(f"Error starting LangGraph Studio: {e}")
        print("Make sure you have installed: pip install langgraph-cli")
        sys.exit(1)
    except KeyboardInterrupt:
        print("\nShutting down LangGraph Studio...")
        sys.exit(0)

if __name__ == "__main__":
    start_langgraph_studio()