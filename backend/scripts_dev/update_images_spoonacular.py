"""
Update missing/duplicate images with Spoonacular API images
"""
import asyncio
import os
import requests
from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv
from pathlib import Path

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

SPOONACULAR_API_KEY = os.environ.get('SPOONACULAR_API_KEY')
MONGO_URL = os.environ['MONGO_URL']
DB_NAME = os.environ['DB_NAME']

# Dishes that need new images
DISHES_TO_UPDATE = [
    "Garlic Naan",
    "Samosa", 
    "Chana Masala",
    "Vegetable Korma",
    "Meatball Sub",
    "Dumplings",
    "Beef & Broccoli",
    "Kung Pao Chicken"
]

def search_spoonacular_image(dish_name):
    """Search Spoonacular for dish image"""
    try:
        # Search for recipes
        search_url = f"https://api.spoonacular.com/recipes/complexSearch"
        params = {
            'apiKey': SPOONACULAR_API_KEY,
            'query': dish_name,
            'number': 1,
            'addRecipeInformation': True
        }
        
        response = requests.get(search_url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        if data.get('results') and len(data['results']) > 0:
            recipe = data['results'][0]
            image_url = recipe.get('image')
            if image_url:
                # Convert to high quality URL
                if 'spoonacular.com' in image_url:
                    # Use 636x393 size for consistency
                    image_url = image_url.replace('312x231', '636x393')
                print(f"✅ Found image for {dish_name}: {image_url}")
                return image_url
        
        print(f"⚠️ No image found for {dish_name}")
        return None
        
    except Exception as e:
        print(f"❌ Error fetching image for {dish_name}: {e}")
        return None

async def update_dish_images():
    """Update dish images in database"""
    client = AsyncIOMotorClient(MONGO_URL)
    db = client[DB_NAME]
    
    updated_count = 0
    
    for dish_name in DISHES_TO_UPDATE:
        print(f"\n🔍 Processing: {dish_name}")
        
        # Get Spoonacular image
        new_image_url = search_spoonacular_image(dish_name)
        
        if new_image_url:
            # Update in database
            result = await db.dishes.update_one(
                {"name": dish_name},
                {"$set": {"image_url": new_image_url}}
            )
            
            if result.modified_count > 0:
                updated_count += 1
                print(f"  ✅ Updated {dish_name} in database")
            else:
                print(f"  ⚠️ Dish {dish_name} not found in database")
        
        # Small delay to avoid rate limiting
        await asyncio.sleep(0.5)
    
    client.close()
    
    print(f"\n\n{'='*50}")
    print(f"✅ Update complete!")
    print(f"📊 Updated {updated_count}/{len(DISHES_TO_UPDATE)} dishes")
    print(f"{'='*50}")

if __name__ == "__main__":
    asyncio.run(update_dish_images())
