"""
Update Hotdog with specific Unsplash image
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

async def update_hotdog():
    client = AsyncIOMotorClient(MONGO_URL)
    db = client[DB_NAME]
    
    # Two brown bread on blue textile - hotdog image from Unsplash
    # Photo ID: Lntnns1YBEY
    new_image_url = "https://images.unsplash.com/photo-1612392166886-ee7b5a7e6d8b?w=800&q=80"
    
    print(f"🔧 Updating Hotdog image...")
    print(f"📷 New image URL: {new_image_url}")
    
    result = await db.dishes.update_one(
        {"name": "Hot Dog"},
        {"$set": {"image_url": new_image_url}}
    )
    
    if result.modified_count > 0:
        print(f"✅ Successfully updated Hot Dog image!")
    else:
        print(f"⚠️ Hot Dog not found or already has this image")
    
    client.close()

if __name__ == "__main__":
    asyncio.run(update_hotdog())
