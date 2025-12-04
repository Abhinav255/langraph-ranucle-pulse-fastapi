from fastapi import HTTPException, Request
from fastapi.responses import JSONResponse
from app.core.logger import logger

class HRMSException(Exception):
    def __init__(self, code: str, message: str, status_code: int = 400):
        self.code = code
        self.message = message
        self.status_code = status_code
        super().__init__(self.message)

async def global_exception_handler(request: Request, exc: Exception):
    if isinstance(exc, HRMSException):
        logger.error(f"HRMS Error: {exc.code} - {exc.message}")
        return JSONResponse(
            status_code=exc.status_code,
            content={"ok": False, "error": {"code": exc.code, "message": exc.message}}
        )
    
    if isinstance(exc, HTTPException):
        return JSONResponse(
            status_code=exc.status_code,
            content={"ok": False, "error": {"code": "HTTP_ERROR", "message": exc.detail}}
        )
    
    logger.error(f"Unhandled error: {str(exc)}")
    return JSONResponse(
        status_code=500,
        content={"ok": False, "error": {"code": "INTERNAL_ERROR", "message": "Internal server error"}}
    )