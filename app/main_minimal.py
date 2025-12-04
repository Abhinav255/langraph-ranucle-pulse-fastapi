"""
Minimal FastAPI server without LangGraph dependencies
This is a temporary solution to get the server running
"""
from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Dict, Any
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = FastAPI(
    title="HRMS Chatbot API",
    description="Minimal HRMS Chatbot Backend API",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Models
class ChatRequest(BaseModel):
    message: str

class ChatResponse(BaseModel):
    ok: bool
    data: Dict[str, Any]

class LoginRequest(BaseModel):
    email: str
    password: str

# Simple auth (for testing)
DEMO_USERS = {
    "employee@company.com": {"password": "password123", "role": "employee", "user_id": "emp_001"},
    "manager@company.com": {"password": "password123", "role": "manager", "user_id": "mgr_001"},
    "hr@company.com": {"password": "password123", "role": "hr", "user_id": "hr_001"},
    "admin@company.com": {"password": "password123", "role": "admin", "user_id": "admin_001"},
}

# Routes
@app.get("/")
async def root():
    return {"message": "HRMS Chatbot API is running (minimal mode)"}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "mode": "minimal"}

@app.post("/api/v1/auth/login")
async def login(request: LoginRequest):
    user = DEMO_USERS.get(request.email)
    if not user or user["password"] != request.password:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    
    return {
        "ok": True,
        "data": {
            "user_id": user["user_id"],
            "role": user["role"],
            "email": request.email,
            "token": f"demo_token_{user['user_id']}"
        }
    }

@app.post("/api/v1/chat")
async def chat(request: ChatRequest):
    # Simple response without LangGraph
    response_text = f"Hello! I received your message: '{request.message}'. "
    response_text += "This is a minimal response while the full LangGraph system is being configured. "
    response_text += "The system will provide more intelligent responses once fully operational."
    
    return ChatResponse(
        ok=True,
        data={
            "response": response_text,
            "status": "minimal_mode"
        }
    )

@app.get("/api/v1/auth/me")
async def get_current_user():
    return {
        "ok": True,
        "data": {
            "user_id": "demo_user",
            "role": "employee",
            "email": "demo@company.com"
        }
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)