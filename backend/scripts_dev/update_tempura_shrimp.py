"""
Update Tempura Shrimp with specific Unsplash image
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

async def update_tempura_shrimp():
    client = AsyncIOMotorClient(MONGO_URL)
    db = client[DB_NAME]
    
    # Tempura shrimp on white plate with lettuce and tomatoes - image from Unsplash
    # Full image URL: https://images.unsplash.com/photo-1673238110633-876516a993c9
    new_image_url = "https://images.unsplash.com/photo-1673238110633-876516a993c9?w=800&q=80"
    
    print(f"🔧 Updating Tempura Shrimp image...")
    print(f"📷 New image URL: {new_image_url}")
    
    result = await db.dishes.update_one(
        {"name": "Tempura Shrimp"},
        {"$set": {"image_url": new_image_url}}
    )
    
    if result.modified_count > 0:
        print(f"✅ Successfully updated Tempura Shrimp image!")
    else:
        print(f"⚠️ Tempura Shrimp not found or already has this image")
    
    client.close()

if __name__ == "__main__":
    asyncio.run(update_tempura_shrimp())
