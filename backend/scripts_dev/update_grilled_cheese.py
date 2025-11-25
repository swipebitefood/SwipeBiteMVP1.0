"""
Update Grilled Cheese with specific Unsplash image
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

async def update_grilled_cheese():
    client = AsyncIOMotorClient(MONGO_URL)
    db = client[DB_NAME]
    
    # Correct Unsplash image URL from the page
    # Full image URL: https://plus.unsplash.com/premium_photo-1739906794633-71adada97314
    new_image_url = "https://plus.unsplash.com/premium_photo-1739906794633-71adada97314?w=800&q=80"
    
    print(f"🔧 Updating Grilled Cheese image...")
    print(f"📷 New image URL: {new_image_url}")
    
    result = await db.dishes.update_one(
        {"name": "Grilled Cheese"},
        {"$set": {"image_url": new_image_url}}
    )
    
    if result.modified_count > 0:
        print(f"✅ Successfully updated Grilled Cheese image!")
    else:
        print(f"⚠️ Grilled Cheese not found or already has this image")
    
    client.close()

if __name__ == "__main__":
    asyncio.run(update_grilled_cheese())
