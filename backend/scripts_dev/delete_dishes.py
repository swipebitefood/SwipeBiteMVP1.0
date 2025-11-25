"""
Delete specific dishes from the database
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

async def delete_dishes():
    client = AsyncIOMotorClient(MONGO_URL)
    db = client[DB_NAME]
    
    # List of dishes to delete
    dishes_to_delete = [
        "Elote",
        "General Tso's Chicken",
        "Vegetable Korma",
        "Dal Tadka"
    ]
    
    print("=" * 60)
    print("DELETING DISHES FROM DATABASE")
    print("=" * 60)
    
    for dish_name in dishes_to_delete:
        print(f"\n🗑️  Attempting to delete: {dish_name}")
        
        result = await db.dishes.delete_one({"name": dish_name})
        
        if result.deleted_count > 0:
            print(f"   ✅ Successfully deleted: {dish_name}")
        else:
            print(f"   ⚠️  Not found: {dish_name}")
    
    # Get total count after deletion
    total_dishes = await db.dishes.count_documents({})
    print("\n" + "=" * 60)
    print(f"📊 Total dishes remaining in database: {total_dishes}")
    print("=" * 60)
    
    client.close()

if __name__ == "__main__":
    asyncio.run(delete_dishes())
