import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def get_auth_cookie():
    """Helper to get authentication cookie"""
    response = client.post("/api/v1/auth/login", json={
        "email": "employee@company.com",
        "password": "password123"
    })
    return response.cookies["hrms_auth"]

def test_chat_authenticated():
    """Test chat with authentication"""
    auth_cookie = get_auth_cookie()
    
    response = client.post(
        "/api/v1/chat",
        json={"message": "What is my leave balance?"},
        cookies={"hrms_auth": auth_cookie}
    )
    
    assert response.status_code == 200
    data = response.json()
    assert data["ok"] is True
    assert "response" in data["data"]

def test_chat_unauthenticated():
    """Test chat without authentication"""
    response = client.post("/api/v1/chat", json={
        "message": "What is my leave balance?"
    })
    
    assert response.status_code == 401
    data = response.json()
    assert data["ok"] is False