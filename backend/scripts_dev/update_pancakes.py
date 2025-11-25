"""
Update Pancakes with specific Unsplash image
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

async def update_pancakes():
    client = AsyncIOMotorClient(MONGO_URL)
    db = client[DB_NAME]
    
    # Stack of pancakes with syrup being poured - image from Unsplash
    # Full image URL: https://plus.unsplash.com/premium_photo-1663854478296-dd00b6257021
    new_image_url = "https://plus.unsplash.com/premium_photo-1663854478296-dd00b6257021?w=800&q=80"
    
    print(f"🔧 Updating Pancakes image...")
    print(f"📷 New image URL: {new_image_url}")
    
    result = await db.dishes.update_one(
        {"name": "Pancakes"},
        {"$set": {"image_url": new_image_url}}
    )
    
    if result.modified_count > 0:
        print(f"✅ Successfully updated Pancakes image!")
    else:
        print(f"⚠️ Pancakes not found or already has this image")
    
    client.close()

if __name__ == "__main__":
    asyncio.run(update_pancakes())
