"""
Update Buffalo Wings with specific Unsplash image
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

async def update_buffalo_wings():
    client = AsyncIOMotorClient(MONGO_URL)
    db = client[DB_NAME]
    
    # Correct Unsplash image URL from the page
    # Full image URL: https://images.unsplash.com/photo-1608039755401-742074f0548d
    new_image_url = "https://images.unsplash.com/photo-1608039755401-742074f0548d?w=800&q=80"
    
    print(f"🔧 Updating Buffalo Wings image...")
    print(f"📷 New image URL: {new_image_url}")
    
    result = await db.dishes.update_one(
        {"name": "Buffalo Wings"},
        {"$set": {"image_url": new_image_url}}
    )
    
    if result.modified_count > 0:
        print(f"✅ Successfully updated Buffalo Wings image!")
    else:
        print(f"⚠️ Buffalo Wings not found or already has this image")
    
    client.close()

if __name__ == "__main__":
    asyncio.run(update_buffalo_wings())
