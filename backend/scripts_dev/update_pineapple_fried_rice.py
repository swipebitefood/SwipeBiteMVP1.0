"""
Update Pineapple Fried Rice with specific Unsplash image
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

async def update_pineapple_fried_rice():
    client = AsyncIOMotorClient(MONGO_URL)
    db = client[DB_NAME]
    
    # Correct Unsplash image URL from the page
    # Full image URL: https://images.unsplash.com/photo-1578160112054-954a67602b88
    new_image_url = "https://images.unsplash.com/photo-1578160112054-954a67602b88?w=800&q=80"
    
    print(f"🔧 Updating Pineapple Fried Rice image...")
    print(f"📷 New image URL: {new_image_url}")
    
    result = await db.dishes.update_one(
        {"name": "Pineapple Fried Rice"},
        {"$set": {"image_url": new_image_url}}
    )
    
    if result.modified_count > 0:
        print(f"✅ Successfully updated Pineapple Fried Rice image!")
    else:
        print(f"⚠️ Pineapple Fried Rice not found or already has this image")
    
    client.close()

if __name__ == "__main__":
    asyncio.run(update_pineapple_fried_rice())
