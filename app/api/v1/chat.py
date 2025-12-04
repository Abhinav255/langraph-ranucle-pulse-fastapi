from fastapi import APIRouter, Depends
from app.models.chat_models import ChatRequest, ChatResponse
from app.core.auth import get_current_user
try:
    from app.langgraph.workflows import hrms_workflow
except ImportError:
    # Fallback to simple workflow if LangGraph is not available
    from app.langgraph.workflows_fallback import hrms_workflow
from app.db.client import get_database
from app.core.logger import logger
from datetime import datetime
try:
    from langsmith import traceable
except ImportError:
    # Fallback decorator if langsmith is not available
    def traceable(name=None):
        def decorator(func):
            return func
        return decorator

router = APIRouter(prefix="/chat", tags=["chat"])

@router.post("", response_model=ChatResponse)
@traceable(name="hrms_chat_endpoint")
async def chat(request: ChatRequest, current_user: dict = Depends(get_current_user)):
    try:
        # Prepare workflow state
        state = {
            "user_id": current_user["user_id"],
            "role": current_user["role"],
            "message": request.message,
            "timestamp": datetime.utcnow()
        }
        
        # Execute workflow
        result = hrms_workflow.invoke(state)
        
        # Save conversation log
        db = get_database()
        await db.conversations.insert_one({
            "user_id": current_user["user_id"],
            "role": current_user["role"],
            "message": request.message,
            "response": result.get("response", "No response generated"),
            "timestamp": datetime.utcnow()
        })
        
        logger.info(f"Chat processed for user {current_user['user_id']}")
        
        return ChatResponse(
            ok=True,
            data={
                "response": result.get("response", "I'm sorry, I couldn't process your request."),
                "status": result.get("status", "completed")
            }
        )
        
    except Exception as e:
        logger.error(f"Chat error for user {current_user['user_id']}: {str(e)}")
        return ChatResponse(
            ok=False,
            data={
                "response": "I apologize, but I encountered an error processing your request. Please try again.",
                "status": "error"
            }
        )