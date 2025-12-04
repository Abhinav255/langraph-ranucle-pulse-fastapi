from typing import List
from app.db.client import get_database
from datetime import datetime, timedelta

class AttendanceRepository:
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
            self._collection = self.db.attendance
        return self._collection
    
    async def get_attendance_summary(self, user_id: str, days: int = 30) -> dict:
        start_date = datetime.utcnow() - timedelta(days=days)
        cursor = self.collection.find({
            "user_id": user_id,
            "date": {"$gte": start_date}
        })
        records = await cursor.to_list(length=None)
        
        total_days = len(records)
        present_days = len([r for r in records if r.get("status") == "present"])
        
        return {
            "total_days": total_days,
            "present_days": present_days,
            "absent_days": total_days - present_days,
            "attendance_percentage": (present_days / total_days * 100) if total_days > 0 else 0
        }

attendance_repo = AttendanceRepository()