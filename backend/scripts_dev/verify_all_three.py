"""
Verify Orange Chicken, Lasagna, and Tacos image updates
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

async def verify_dishes():
    client = AsyncIOMotorClient(MONGO_URL)
    db = client[DB_NAME]
    
    dishes_to_check = ["Orange Chicken", "Lasagna", "Tacos"]
    
    print("=" * 60)
    print("VERIFICATION RESULTS")
    print("=" * 60)
    
    for dish_name in dishes_to_check:
        dish = await db.dishes.find_one({"name": dish_name})
        
        if dish:
            print(f"\n✅ Found: {dish.get('name')}")
            print(f"   Image URL: {dish.get('image_url', 'N/A')}")
        else:
            print(f"\n❌ Not found: {dish_name}")
    
    print("\n" + "=" * 60)
    client.close()

if __name__ == "__main__":
    asyncio.run(verify_dishes())
