from pydantic import BaseModel, EmailStr
from typing import Optional

class LoginRequest(BaseModel):
    email: EmailStr
    password: str

class LoginResponse(BaseModel):
    ok: bool
    data: Optional[dict] = None

class UserResponse(BaseModel):
    user_id: str
    email: str
    name: str
    role: str