import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
from app.config import settings

async def create_users_collection():
    """Create users collection with proper indexes"""
    client = AsyncIOMotorClient(settings.mongodb_uri)
    db = client.hrms
    
    # Create users collection
    await db.create_collection("users")
    
    # Create indexes
    await db.users.create_index("email", unique=True)
    await db.users.create_index("role")
    
    print("Users collection created with indexes")
    client.close()

async def create_other_collections():
    """Create other required collections"""
    client = AsyncIOMotorClient(settings.mongodb_uri)
    db = client.hrms
    
    # Create collections
    collections = ["leaves", "attendance", "conversations"]
    
    for collection_name in collections:
        await db.create_collection(collection_name)
        
        if collection_name == "leaves":
            await db.leaves.create_index("user_id")
            await db.leaves.create_index("status")
        elif collection_name == "attendance":
            await db.attendance.create_index("user_id")
            await db.attendance.create_index("date")
        elif collection_name == "conversations":
            await db.conversations.create_index("user_id")
            await db.conversations.create_index("timestamp")
    
    print("All collections created successfully")
    client.close()

async def main():
    await create_users_collection()
    await create_other_collections()

if __name__ == "__main__":
    asyncio.run(main())