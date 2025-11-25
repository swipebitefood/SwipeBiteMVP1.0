"""
Update ALL dishes with high-quality Spoonacular images
"""
import asyncio
import os
import requests
from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv
from pathlib import Path
import time

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

SPOONACULAR_API_KEY = os.environ.get('SPOONACULAR_API_KEY')
MONGO_URL = os.environ['MONGO_URL']
DB_NAME = os.environ['DB_NAME']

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
                # Convert to high quality URL (636x393)
                if 'spoonacular.com' in image_url:
                    image_url = image_url.replace('312x231', '636x393')
                    image_url = image_url.replace('240x150', '636x393')
                print(f"✅ Found image for {dish_name}")
                print(f"   URL: {image_url[:80]}...")
                return image_url
        
        print(f"⚠️ No image found for {dish_name}")
        return None
        
    except requests.exceptions.HTTPError as e:
        if e.response.status_code == 402:
            print(f"❌ API quota exceeded for {dish_name}")
        else:
            print(f"❌ HTTP error fetching image for {dish_name}: {e}")
        return None
    except Exception as e:
        print(f"❌ Error fetching image for {dish_name}: {e}")
        return None

async def update_all_dishes():
    """Update all dishes with Spoonacular images"""
    client = AsyncIOMotorClient(MONGO_URL)
    db = client[DB_NAME]
    
    # Get all dishes from database
    dishes = await db.dishes.find({}).to_list(length=100)
    
    print(f"\n{'='*60}")
    print(f"🔍 Found {len(dishes)} dishes in database")
    print(f"🔑 Using Spoonacular API Key: {SPOONACULAR_API_KEY[:10]}...")
    print(f"{'='*60}\n")
    
    updated_count = 0
    failed_count = 0
    skipped_count = 0
    
    for i, dish in enumerate(dishes, 1):
        dish_name = dish['name']
        print(f"\n[{i}/{len(dishes)}] Processing: {dish_name}")
        
        # Get Spoonacular image
        new_image_url = search_spoonacular_image(dish_name)
        
        if new_image_url:
            # Update in database
            result = await db.dishes.update_one(
                {"_id": dish["_id"]},
                {"$set": {"image_url": new_image_url}}
            )
            
            if result.modified_count > 0:
                updated_count += 1
                print(f"  ✅ Updated {dish_name} in database")
            else:
                skipped_count += 1
                print(f"  ℹ️ {dish_name} already has this image")
        else:
            failed_count += 1
            print(f"  ❌ Could not find image for {dish_name}")
        
        # Rate limiting - wait between requests
        if i < len(dishes):
            time.sleep(0.5)
    
    client.close()
    
    print(f"\n\n{'='*60}")
    print(f"✅ Update complete!")
    print(f"{'='*60}")
    print(f"📊 Results:")
    print(f"   ✅ Successfully updated: {updated_count}")
    print(f"   ❌ Failed to fetch: {failed_count}")
    print(f"   ℹ️ Already up-to-date: {skipped_count}")
    print(f"   📝 Total processed: {len(dishes)}")
    print(f"{'='*60}\n")

if __name__ == "__main__":
    asyncio.run(update_all_dishes())
