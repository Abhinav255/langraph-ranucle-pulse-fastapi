"""
Fallback workflow implementation without LangGraph dependencies
This is a temporary solution to get the FastAPI server running
"""
from typing import Dict, Any
from app.core.auth import get_current_user_from_token

class SimpleFallbackWorkflow:
    """Simple workflow that mimics LangGraph behavior without dependencies"""
    
    def __init__(self):
        pass
    
    def invoke(self, state: Dict[str, Any]) -> Dict[str, Any]:
        """Simple invoke method that processes the request"""
        try:
            # Extract message and user info
            message = state.get("message", "")
            user = state.get("user")
            
            # Simple response based on user role
            if user and hasattr(user, 'role'):
                role = user.role
                response = f"Hello {role}! I received your message: '{message}'. "
                response += "The full LangGraph workflow is temporarily unavailable. "
                response += "Please check the system configuration."
            else:
                response = "Hello! I received your message but couldn't determine your role. "
                response += "Please ensure you're properly authenticated."
            
            return {
                "response": response,
                "status": "success"
            }
            
        except Exception as e:
            return {
                "response": f"Error processing request: {str(e)}",
                "status": "error"
            }

# Create the fallback workflow instance
hrms_workflow = SimpleFallbackWorkflow()