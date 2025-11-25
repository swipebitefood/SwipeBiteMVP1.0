"""
Update Tacos with a new specific Unsplash image.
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

async def update_tacos():
    client = AsyncIOMotorClient(MONGO_URL)
    db = client[DB_NAME]
    
    # Mexican cochinita pibil tacos with habanero sauce - image from Unsplash
    # Full image URL: https://plus.unsplash.com/premium_photo-1661730329741-b3bf77019b39
    new_image_url = "https://plus.unsplash.com/premium_photo-1661730329741-b3bf77019b39?w=800&q=80"
    
    print(f"🔧 Updating Tacos image...")
    print(f"📷 New image URL: {new_image_url}")
    
    result = await db.dishes.update_one(
        {"name": "Tacos"},
        {"$set": {"image_url": new_image_url}}
    )
    
    if result.modified_count > 0:
        print(f"✅ Successfully updated Tacos image!")
    else:
        print(f"⚠️ Tacos not found or already has this image")
    
    client.close()

if __name__ == "__main__":
    asyncio.run(update_tacos())
