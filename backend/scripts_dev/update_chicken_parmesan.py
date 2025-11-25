"""
Update Chicken Parmesan with specific Unsplash image
"""
import asyncio
import os
from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv
from pathlib import Path

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

MONGO_URL = os.environ['MONGO_URL']
DB_NAME = os.environ['DB_NAME']

async def update_chicken_parmesan():
    client = AsyncIOMotorClient(MONGO_URL)
    db = client[DB_NAME]
    
    # Chicken Parmesan with meat and broccoli - image from Unsplash
    # Full image URL: https://images.unsplash.com/photo-1632778149955-e80f8ceca2e8
    new_image_url = "https://images.unsplash.com/photo-1632778149955-e80f8ceca2e8?w=800&q=80"
    
    print(f"🔧 Updating Chicken Parmesan image...")
    print(f"📷 New image URL: {new_image_url}")
    
    result = await db.dishes.update_one(
        {"name": "Chicken Parmesan"},
        {"$set": {"image_url": new_image_url}}
    )
    
    if result.modified_count > 0:
        print(f"✅ Successfully updated Chicken Parmesan image!")
    else:
        print(f"⚠️ Chicken Parmesan not found or already has this image")
    
    client.close()

if __name__ == "__main__":
    asyncio.run(update_chicken_parmesan())
