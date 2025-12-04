import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
from app.config import settings
from app.core.auth import get_password_hash

async def seed_users():
    """Seed initial users for testing"""
    client = AsyncIOMotorClient(settings.mongodb_uri)
    db = client.hrms
    
    # Test users
    users = [
        {
            "_id": "emp001",
            "email": "employee@company.com",
            "password": get_password_hash("password123"),
            "name": "John Employee",
            "role": "employee",
            "department": "Engineering",
            "employee_id": "EMP001"
        },
        {
            "_id": "mgr001",
            "email": "manager@company.com",
            "password": get_password_hash("password123"),
            "name": "Jane Manager",
            "role": "manager",
            "department": "Engineering",
            "employee_id": "MGR001"
        },
        {
            "_id": "hr001",
            "email": "hr@company.com",
            "password": get_password_hash("password123"),
            "name": "Bob HR",
            "role": "hr",
            "department": "Human Resources",
            "employee_id": "HR001"
        },
        {
            "_id": "admin001",
            "email": "admin@company.com",
            "password": get_password_hash("password123"),
            "name": "Alice Admin",
            "role": "admin",
            "department": "IT",
            "employee_id": "ADM001"
        }
    ]
    
    # Insert users (ignore duplicates)
    for user in users:
        try:
            await db.users.insert_one(user)
            print(f"Created user: {user['email']}")
        except Exception as e:
            print(f"User {user['email']} already exists or error: {e}")
    
    print("User seeding completed")
    client.close()

if __name__ == "__main__":
    asyncio.run(seed_users())