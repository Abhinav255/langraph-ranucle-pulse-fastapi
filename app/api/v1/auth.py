from fastapi import APIRouter, Response, Depends
from app.models.auth_models import LoginRequest, LoginResponse, UserResponse
from app.services.user_service import user_service
from app.core.auth import create_access_token, get_current_user
from app.core.logger import logger

router = APIRouter(prefix="/auth", tags=["authentication"])

@router.post("/login", response_model=LoginResponse)
async def login(credentials: LoginRequest, response: Response):
    user = await user_service.authenticate_user(credentials.email, credentials.password)
    
    # Create JWT token
    token_data = {
        "user_id": user["user_id"],
        "role": user["role"],
        "email": user["email"],
        "name": user["name"]
    }
    token = create_access_token(token_data)
    
    # Set HttpOnly cookie
    response.set_cookie(
        key="hrms_auth",
        value=token,
        httponly=True,
        secure=True,
        samesite="lax",
        max_age=3600  # 1 hour
    )
    
    logger.info(f"User {user['email']} logged in successfully")
    
    return LoginResponse(
        ok=True,
        data={
            "user": UserResponse(**user),
            "message": "Login successful"
        }
    )

@router.post("/logout")
async def logout(response: Response):
    response.delete_cookie(key="hrms_auth")
    return {"ok": True, "data": {"message": "Logout successful"}}

@router.get("/me", response_model=UserResponse)
async def get_current_user_info(current_user: dict = Depends(get_current_user)):
    return UserResponse(**current_user)