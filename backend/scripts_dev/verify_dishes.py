import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
import os
from dotenv import load_dotenv
from pathlib import Path

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

mongo_url = os.environ['MONGO_URL']
db_name = os.environ['DB_NAME']

async def verify_dishes():
    client = AsyncIOMotorClient(mongo_url)
    db = client[db_name]
    
    # Count dishes
    count = await db.dishes.count_documents({})
    print(f"✅ Total dishes in database: {count}")
    
    # Get first 5 dishes
    dishes = await db.dishes.find().limit(5).to_list(5)
    
    print("\n📊 First 5 dishes:")
    for dish in dishes:
        print(f"  - {dish.get('name')} ({dish.get('cuisine')})")
        print(f"    Image: {dish.get('image_url', 'N/A')[:80]}...")
    
    # Count by cuisine
    print("\n🌍 Dishes by cuisine:")
    cuisines = await db.dishes.distinct("cuisine")
    for cuisine in sorted(cuisines):
        count = await db.dishes.count_documents({"cuisine": cuisine})
        print(f"  - {cuisine}: {count} dishes")
    
    client.close()

if __name__ == "__main__":
    asyncio.run(verify_dishes())
