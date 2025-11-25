"""
Manually update dishes with curated high-quality Unsplash images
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

# Curated high-quality images from Unsplash
IMAGE_UPDATES = {
    "Garlic Naan": "https://images.unsplash.com/photo-1601050690597-df0568f70950?w=800&q=80",
    "Samosa": "https://images.unsplash.com/photo-1601050690117-f8d6d7bdc9fc?w=800&q=80",
    "Chana Masala": "https://images.unsplash.com/photo-1585937421612-70a008356fbe?w=800&q=80",
    "Vegetable Korma": "https://images.unsplash.com/photo-1631452180519-c014fe946bc7?w=800&q=80",
    "Meatball Sub": "https://images.unsplash.com/photo-1621996346565-e3dbc646d9a9?w=800&q=80",
    "Dumplings": "https://images.unsplash.com/photo-1496116218417-1a781b1c416c?w=800&q=80",
    "Beef & Broccoli": "https://images.unsplash.com/photo-1603133872878-684f208fb84b?w=800&q=80",
    "Kung Pao Chicken": "https://images.unsplash.com/photo-1525755662778-989d0524087e?w=800&q=80"
}

async def update_dish_images():
    """Update dish images in database"""
    client = AsyncIOMotorClient(MONGO_URL)
    db = client[DB_NAME]
    
    updated_count = 0
    
    for dish_name, new_image_url in IMAGE_UPDATES.items():
        print(f"\n🔍 Processing: {dish_name}")
        print(f"  📷 New image: {new_image_url}")
        
        # Update in database
        result = await db.dishes.update_one(
            {"name": dish_name},
            {"$set": {"image_url": new_image_url}}
        )
        
        if result.modified_count > 0:
            updated_count += 1
            print(f"  ✅ Updated {dish_name} in database")
        else:
            print(f"  ⚠️ Dish {dish_name} not found in database or already has this image")
    
    client.close()
    
    print(f"\n\n{'='*50}")
    print(f"✅ Update complete!")
    print(f"📊 Updated {updated_count}/{len(IMAGE_UPDATES)} dishes")
    print(f"{'='*50}")

if __name__ == "__main__":
    asyncio.run(update_dish_images())
