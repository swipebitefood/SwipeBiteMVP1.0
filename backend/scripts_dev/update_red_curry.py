"""
Update Red Curry with specific Unsplash image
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

async def update_red_curry():
    client = AsyncIOMotorClient(MONGO_URL)
    db = client[DB_NAME]
    
    # Red Curry in black cooking pot - image from Unsplash
    # Full image URL: https://images.unsplash.com/photo-1596797038530-2c107229654b
    new_image_url = "https://images.unsplash.com/photo-1596797038530-2c107229654b?w=800&q=80"
    
    print(f"🔧 Updating Red Curry image...")
    print(f"📷 New image URL: {new_image_url}")
    
    result = await db.dishes.update_one(
        {"name": "Red Curry"},
        {"$set": {"image_url": new_image_url}}
    )
    
    if result.modified_count > 0:
        print(f"✅ Successfully updated Red Curry image!")
    else:
        print(f"⚠️ Red Curry not found or already has this image")
    
    client.close()

if __name__ == "__main__":
    asyncio.run(update_red_curry())
