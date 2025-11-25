"""
Update Lasagna with a specific Unsplash image.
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

async def update_lasagna():
    client = AsyncIOMotorClient(MONGO_URL)
    db = client[DB_NAME]
    
    # White plate topped with lasagna covered in sauce - image from Unsplash
    # Full image URL: https://images.unsplash.com/photo-1709429790175-b02bb1b19207
    new_image_url = "https://images.unsplash.com/photo-1709429790175-b02bb1b19207?w=800&q=80"
    
    print(f"🔧 Updating Lasagna image...")
    print(f"📷 New image URL: {new_image_url}")
    
    result = await db.dishes.update_one(
        {"name": "Lasagna"},
        {"$set": {"image_url": new_image_url}}
    )
    
    if result.modified_count > 0:
        print(f"✅ Successfully updated Lasagna image!")
    else:
        print(f"⚠️ Lasagna not found or already has this image")
    
    client.close()

if __name__ == "__main__":
    asyncio.run(update_lasagna())
