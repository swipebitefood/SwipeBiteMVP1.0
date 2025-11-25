"""
Fix the 16 dishes that couldn't find Spoonacular images
Using high-quality curated Unsplash images as fallback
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

# Curated high-quality images for dishes without Spoonacular matches
IMAGE_UPDATES = {
    "California Roll": "https://images.unsplash.com/photo-1579584425555-c3ce17fd4351?w=800&q=80",
    "Chicken Katsu": "https://images.unsplash.com/photo-1604329760661-e71dc83f8f26?w=800&q=80",
    "Chicken Biryani": "https://images.unsplash.com/photo-1563379091339-03b21ab4a4f8?w=800&q=80",
    "Malai Kofta": "https://images.unsplash.com/photo-1631452180519-c014fe946bc7?w=800&q=80",
    "Dal Tadka": "https://images.unsplash.com/photo-1546833999-b9f581a1996d?w=800&q=80",
    "Vegetable Korma": "https://images.unsplash.com/photo-1589302168068-964664d93dc0?w=800&q=80",
    "Guacamole & Chips": "https://images.unsplash.com/photo-1541592106381-b31e9678c0ce?w=800&q=80",
    "Elote": "https://images.unsplash.com/photo-1593759608825-37f29e5c8a25?w=800&q=80",
    "Tom Yum Soup": "https://images.unsplash.com/photo-1562565652-a0d8f0c59eb4?w=800&q=80",
    "Drunken Noodles": "https://images.unsplash.com/photo-1626804475297-41608ea09aeb?w=800&q=80",
    "Thai Iced Tea": "https://images.unsplash.com/photo-1556679343-c7306c1976bc?w=800&q=80",
    "Spaghetti Carbonara": "https://images.unsplash.com/photo-1612874742237-6526221588e3?w=800&q=80",
    "Margherita Pizza": "https://images.unsplash.com/photo-1574071318508-1cdbab80d002?w=800&q=80",
    "Fettuccine Alfredo": "https://images.unsplash.com/photo-1645112411341-6c4fd023714a?w=800&q=80",
    "General Tso's Chicken": "https://images.unsplash.com/photo-1596040033229-a0b551b1e0cf?w=800&q=80",
    "Crab Rangoon": "https://images.unsplash.com/photo-1626082927389-6364b68d87f4?w=800&q=80",
}

async def update_dish_images():
    """Update dish images in database"""
    client = AsyncIOMotorClient(MONGO_URL)
    db = client[DB_NAME]
    
    updated_count = 0
    
    print(f"\n{'='*60}")
    print(f"🔧 Fixing {len(IMAGE_UPDATES)} dishes with Unsplash fallback images")
    print(f"{'='*60}\n")
    
    for dish_name, new_image_url in IMAGE_UPDATES.items():
        print(f"🔍 Processing: {dish_name}")
        print(f"  📷 Fallback image: {new_image_url[:60]}...")
        
        # Update in database
        result = await db.dishes.update_one(
            {"name": dish_name},
            {"$set": {"image_url": new_image_url}}
        )
        
        if result.modified_count > 0:
            updated_count += 1
            print(f"  ✅ Updated {dish_name} in database\n")
        else:
            print(f"  ⚠️ Dish {dish_name} not found or already has this image\n")
    
    client.close()
    
    print(f"{'='*60}")
    print(f"✅ Fallback update complete!")
    print(f"📊 Updated {updated_count}/{len(IMAGE_UPDATES)} dishes")
    print(f"{'='*60}\n")

if __name__ == "__main__":
    asyncio.run(update_dish_images())
