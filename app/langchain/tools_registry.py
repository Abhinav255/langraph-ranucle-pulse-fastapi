from langchain.tools import BaseTool
from typing import List
from app.tools.apply_leave import ApplyLeaveTool
from app.tools.get_leave_balance import GetLeaveBalanceTool
from app.tools.attendance_summary import AttendanceSummaryTool

def get_tools_for_role(role: str, user_id: str) -> List[BaseTool]:
    """Get available tools based on user role"""
    tools = []
    
    if role == "employee":
        tools.extend([
            ApplyLeaveTool(user_id=user_id),
            GetLeaveBalanceTool(user_id=user_id),
            AttendanceSummaryTool(user_id=user_id)
        ])
    elif role == "manager":
        # Stub - future implementation
        pass
    elif role == "hr":
        # Stub - future implementation
        pass
    elif role == "admin":
        # Stub - future implementation
        pass
    
    return tools