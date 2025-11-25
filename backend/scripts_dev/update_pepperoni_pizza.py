import asyncio
import os
from dotenv import load_dotenv
from motor.motor_asyncio import AsyncIOMotorClient

load_dotenv()

MONGO_URL = os.getenv("MONGO_URL")
DB_NAME = os.getenv("DB_NAME", "test_database")

if not MONGO_URL:
    raise EnvironmentError("MONGO_URL not found in environment variables")

async def update_pepperoni_pizza():
    client = AsyncIOMotorClient(MONGO_URL)
    db = client[DB_NAME]
    
    new_image_url = "https://plus.unsplash.com/premium_photo-1733259709671-9dbf22bf02cc?w=800&q=80"
    
    result = await db.dishes.update_one(
        {"name": {"$regex": "^pepperoni pizza$", "$options": "i"}},
        {"$set": {"image_url": new_image_url}}
    )
    
    if result.matched_count > 0:
        print(f"✅ Updated Pepperoni Pizza image")
        print(f"   Matched: {result.matched_count}")
        print(f"   Modified: {result.modified_count}")
        print(f"   New URL: {new_image_url}")
    else:
        print(f"❌ Pepperoni Pizza not found in database")
    
    client.close()

if __name__ == "__main__":
    asyncio.run(update_pepperoni_pizza())
