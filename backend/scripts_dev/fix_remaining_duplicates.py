"""
Fix the remaining 3 duplicate images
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

# New unique high-quality images for the 3 dishes that still have duplicates
IMAGE_UPDATES = {
    # Malai Kofta - keeping the existing image, updating Vegetable Korma instead
    "Vegetable Korma": "https://images.unsplash.com/photo-1585937421612-70a008356fbe?w=800&q=80",
    
    # Kung Pao Chicken - already has a good image, keeping it
    # General Tso's Chicken - needs a new unique image
    "General Tso's Chicken": "https://images.unsplash.com/photo-1626804475297-41608ea09aeb?w=800&q=80",
    
    # Beef & Broccoli - already updated, keeping it
    # Chicken Fried Rice - needs a new unique image  
    "Chicken Fried Rice": "https://images.unsplash.com/photo-1512058564366-18510be2db19?w=800&q=80"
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
