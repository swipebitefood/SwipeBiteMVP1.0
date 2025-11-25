import asyncio
import os
from dotenv import load_dotenv
from motor.motor_asyncio import AsyncIOMotorClient

load_dotenv()

MONGO_URL = os.getenv("MONGO_URL")
DB_NAME = os.getenv("DB_NAME", "test_database")

if not MONGO_URL:
    raise EnvironmentError("MONGO_URL not found in environment variables")

async def delete_thai_iced_tea():
    client = AsyncIOMotorClient(MONGO_URL)
    db = client[DB_NAME]
    
    result = await db.dishes.delete_one(
        {"name": {"$regex": "^thai iced tea$", "$options": "i"}}
    )
    
    if result.deleted_count > 0:
        print(f"✅ Deleted Thai Iced Tea from database")
        print(f"   Deleted count: {result.deleted_count}")
    else:
        print(f"❌ Thai Iced Tea not found in database")
    
    # Check total dishes after deletion
    total_dishes = await db.dishes.count_documents({})
    print(f"📊 Total dishes remaining: {total_dishes}")
    
    client.close()

if __name__ == "__main__":
    asyncio.run(delete_thai_iced_tea())
