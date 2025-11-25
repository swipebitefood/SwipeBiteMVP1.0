"""
Update Orange Chicken with a specific Unsplash image.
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

async def update_orange_chicken():
    client = AsyncIOMotorClient(MONGO_URL)
    db = client[DB_NAME]
    
    # Orange fillet with broccoli - image from Unsplash
    # Full image URL: https://images.unsplash.com/photo-1525755662778-989d0524087e
    new_image_url = "https://images.unsplash.com/photo-1525755662778-989d0524087e?w=800&q=80"
    
    print(f"🔧 Updating Orange Chicken image...")
    print(f"📷 New image URL: {new_image_url}")
    
    result = await db.dishes.update_one(
        {"name": "Orange Chicken"},
        {"$set": {"image_url": new_image_url}}
    )
    
    if result.modified_count > 0:
        print(f"✅ Successfully updated Orange Chicken image!")
    else:
        print(f"⚠️ Orange Chicken not found or already has this image")
    
    client.close()

if __name__ == "__main__":
    asyncio.run(update_orange_chicken())
