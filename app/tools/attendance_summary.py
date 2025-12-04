from langchain.tools import BaseTool
from pydantic import BaseModel, Field
from typing import Type
import json

class AttendanceSummaryInput(BaseModel):
    days: int = Field(default=30, description="Number of days to look back (default: 30)")

class AttendanceSummaryTool(BaseTool):
    name: str = "attendance_summary"
    description: str = "Get attendance summary for specified number of days"
    args_schema: Type[BaseModel] = AttendanceSummaryInput
    
    def __init__(self, user_id: str):
        super().__init__()
        object.__setattr__(self, 'user_id_value', user_id)
    
    def _run(self, days: int = 30) -> str:
        try:
            summary = {
                "period_days": days,
                "working_days": 22,
                "present_days": 20,
                "absent_days": 2,
                "attendance_percentage": 90.9,
                "late_arrivals": 3,
                "early_departures": 1
            }
            
            return json.dumps({
                "success": True,
                "summary": summary,
                "message": f"Attendance summary for last {days} days retrieved successfully"
            })
            
        except Exception as e:
            return json.dumps({"error": f"Failed to get attendance summary: {str(e)}"})
    
    async def _arun(self, days: int = 30) -> str:
        return self._run(days)