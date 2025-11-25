"""
Verify Tempura Shrimp image update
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

async def verify_tempura_shrimp():
    client = AsyncIOMotorClient(MONGO_URL)
    db = client[DB_NAME]
    
    dish = await db.dishes.find_one({"name": "Tempura Shrimp"})
    
    if dish:
        print(f"✅ Found Tempura Shrimp:")
        print(f"   Name: {dish.get('name')}")
        print(f"   Image URL: {dish.get('image_url', 'N/A')}")
    else:
        print("❌ Tempura Shrimp not found")
    
    client.close()

if __name__ == "__main__":
    asyncio.run(verify_tempura_shrimp())
