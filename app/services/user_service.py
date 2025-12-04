from typing import Optional
from app.db.repos.user_repo import user_repo
from app.core.auth import verify_password
from app.core.errors import HRMSException

class UserService:
    async def authenticate_user(self, email: str, password: str) -> dict:
        user = await user_repo.find_by_email(email)
        if not user:
            raise HRMSException("INVALID_CREDENTIALS", "Invalid email or password", 401)
        
        if not verify_password(password, user["password"]):
            raise HRMSException("INVALID_CREDENTIALS", "Invalid email or password", 401)
        
        return {
            "user_id": str(user["_id"]),
            "email": user["email"],
            "name": user["name"],
            "role": user["role"]
        }

user_service = UserService()