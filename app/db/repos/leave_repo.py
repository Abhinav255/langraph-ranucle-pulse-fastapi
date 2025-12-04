from typing import List, Optional
from app.db.client import get_database
from datetime import datetime

class LeaveRepository:
    def __init__(self):
        self._db = None
        self._collection = None
    
    @property
    def db(self):
        if self._db is None:
            self._db = get_database()
        return self._db
    
    @property
    def collection(self):
        if self._collection is None:
            self._collection = self.db.leaves
        return self._collection
    
    async def get_user_leaves(self, user_id: str) -> List[dict]:
        cursor = self.collection.find({"user_id": user_id})
        return await cursor.to_list(length=None)
    
    async def get_leave_balance(self, user_id: str) -> dict:
        # Mock implementation - in real app, calculate from leave policies
        return {
            "annual_leave": 20,
            "sick_leave": 10,
            "used_annual": 5,
            "used_sick": 2
        }
    
    async def apply_leave(self, leave_data: dict) -> str:
        leave_data["created_at"] = datetime.utcnow()
        leave_data["status"] = "pending"
        result = await self.collection.insert_one(leave_data)
        return str(result.inserted_id)

leave_repo = LeaveRepository()