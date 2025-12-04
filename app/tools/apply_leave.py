from langchain.tools import BaseTool
from pydantic import BaseModel, Field
from typing import Type
import json
from datetime import datetime
import pymongo
from app.config import settings

class ApplyLeaveInput(BaseModel):
    leave_type: str = Field(description="Type of leave (annual, sick, personal)")
    start_date: str = Field(description="Start date in YYYY-MM-DD format")
    end_date: str = Field(description="End date in YYYY-MM-DD format")
    reason: str = Field(description="Reason for leave")

class ApplyLeaveTool(BaseTool):
    name: str = "apply_leave"
    description: str = "Apply for leave by specifying type, dates, and reason"
    args_schema: Type[BaseModel] = ApplyLeaveInput
    
    def __init__(self, user_id: str):
        super().__init__()
        object.__setattr__(self, 'user_id_value', user_id)
    
    def _run(self, leave_type: str, start_date: str, end_date: str, reason: str) -> str:
        try:
            user_id = object.__getattribute__(self, 'user_id_value')
            
            # Validate dates
            start_dt = datetime.strptime(start_date, "%Y-%m-%d")
            end_dt = datetime.strptime(end_date, "%Y-%m-%d")
            
            if start_dt > end_dt:
                return json.dumps({"error": "Start date cannot be after end date"})
            
            # Create leave application data
            leave_data = {
                "user_id": user_id,
                "leave_type": leave_type,
                "start_date": start_dt,
                "end_date": end_dt,
                "reason": reason,
                "days_requested": (end_dt - start_dt).days + 1,
                "status": "pending",
                "created_at": datetime.utcnow()
            }
            
            # Save to database using sync MongoDB client
            client = pymongo.MongoClient(settings.mongodb_uri)
            db = client.get_database()
            result = db.leaves.insert_one(leave_data)
            leave_id = str(result.inserted_id)
            client.close()
            
            return json.dumps({
                "success": True,
                "message": f"Leave application submitted successfully for {leave_data['days_requested']} days",
                "leave_id": leave_id,
                "leave_type": leave_type,
                "dates": f"{start_date} to {end_date}"
            })
            
        except ValueError as e:
            return json.dumps({"error": f"Invalid date format: {str(e)}"})
        except Exception as e:
            return json.dumps({"error": f"Failed to apply leave: {str(e)}"})
    
    async def _arun(self, leave_type: str, start_date: str, end_date: str, reason: str) -> str:
        return self._run(leave_type, start_date, end_date, reason)