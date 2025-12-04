import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_login_success():
    """Test successful login"""
    response = client.post("/api/v1/auth/login", json={
        "email": "employee@company.com",
        "password": "password123"
    })
    assert response.status_code == 200
    data = response.json()
    assert data["ok"] is True
    assert "hrms_auth" in response.cookies

def test_login_invalid_credentials():
    """Test login with invalid credentials"""
    response = client.post("/api/v1/auth/login", json={
        "email": "invalid@company.com",
        "password": "wrongpassword"
    })
    assert response.status_code == 401
    data = response.json()
    assert data["ok"] is False

def test_logout():
    """Test logout"""
    response = client.post("/api/v1/auth/logout")
    assert response.status_code == 200
    data = response.json()
    assert data["ok"] is True