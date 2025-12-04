from datetime import datetime, timedelta
from typing import Optional
from jose import JWTError, jwt
from passlib.context import CryptContext
from fastapi import Depends, HTTPException, Request
from app.config import settings
from app.core.errors import HRMSException

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)

def create_access_token(data: dict) -> str:
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=settings.jwt_exp_minutes)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, settings.secret_key, algorithm=settings.jwt_algorithm)

def verify_token(token: str) -> dict:
    try:
        payload = jwt.decode(token, settings.secret_key, algorithms=[settings.jwt_algorithm])
        return payload
    except JWTError:
        raise HRMSException("INVALID_TOKEN", "Invalid authentication token", 401)

async def get_current_user(request: Request) -> dict:
    token = request.cookies.get("hrms_auth")
    if not token:
        raise HRMSException("NO_TOKEN", "Authentication required", 401)
    
    payload = verify_token(token)
    user_id = payload.get("user_id")
    if not user_id:
        raise HRMSException("INVALID_TOKEN", "Invalid token payload", 401)
    
    return {
        "user_id": payload.get("user_id"),
        "role": payload.get("role"),
        "email": payload.get("email"),
        "name": payload.get("name")
    }