from typing import Optional
from app.db.client import get_database
from app.core.errors import HRMSException

class UserRepository:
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
            self._collection = self.db.users
        return self._collection
    
    async def find_by_email(self, email: str) -> Optional[dict]:
        return await self.collection.find_one({"email": email})
    
    async def find_by_id(self, user_id: str) -> Optional[dict]:
        return await self.collection.find_one({"_id": user_id})
    
    async def create_user(self, user_data: dict) -> str:
        result = await self.collection.insert_one(user_data)
        return str(result.inserted_id)

user_repo = UserRepository()