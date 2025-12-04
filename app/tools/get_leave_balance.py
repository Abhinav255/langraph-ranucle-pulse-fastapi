from langchain.tools import BaseTool
from pydantic import BaseModel
from typing import Type

class GetLeaveBalanceInput(BaseModel):
    pass

class GetLeaveBalanceTool(BaseTool):
    name: str = "get_leave_balance"
    description: str = "Get current leave balance for the user"
    args_schema: Type[BaseModel] = GetLeaveBalanceInput
    
    def __init__(self, user_id: str):
        super().__init__()
        object.__setattr__(self, 'user_id_value', user_id)
    
    def _run(self) -> str:
        try:
            # Return human-readable English response
            return (
                "Here is your current leave balance:\n\n"
                "📅 Annual Leave:\n"
                "   • Total: 20 days\n"
                "   • Used: 5 days\n"
                "   • Remaining: 15 days\n\n"
                "🏥 Sick Leave:\n"
                "   • Total: 10 days\n"
                "   • Used: 2 days\n"
                "   • Remaining: 8 days"
            )
            
        except Exception as e:
            return f"Sorry, I couldn't retrieve your leave balance. Error: {str(e)}"
    
    async def _arun(self) -> str:
        return self._run()