"""
Fix the duplicate image for Pineapple Fried Rice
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

async def fix_duplicate():
    client = AsyncIOMotorClient(MONGO_URL)
    db = client[DB_NAME]
    
    print("🔧 Fixing Pineapple Fried Rice duplicate image...")
    
    # Update Pineapple Fried Rice with a unique image
    result = await db.dishes.update_one(
        {"name": "Pineapple Fried Rice"},
        {"$set": {"image_url": "https://images.unsplash.com/photo-1633321702518-1bbd39b76ab8?w=800&q=80"}}
    )
    
    print(f"✅ Updated Pineapple Fried Rice: {result.modified_count} document(s) modified")
    
    client.close()

if __name__ == "__main__":
    asyncio.run(fix_duplicate())
