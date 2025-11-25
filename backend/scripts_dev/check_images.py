"""
Check for duplicate images in the database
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

async def check_images():
    """Check for duplicate images"""
    client = AsyncIOMotorClient(MONGO_URL)
    db = client[DB_NAME]
    
    # Get all dishes
    dishes = await db.dishes.find({}).to_list(length=100)
    
    # Track image URLs
    image_urls = {}
    duplicates = []
    
    for dish in dishes:
        img_url = dish.get('image_url', '')
        if img_url in image_urls:
            duplicates.append({
                'dishes': [image_urls[img_url], dish['name']],
                'url': img_url
            })
        else:
            image_urls[img_url] = dish['name']
    
    print(f"Total dishes: {len(dishes)}")
    print(f"Unique images: {len(image_urls)}")
    
    if duplicates:
        print(f"\nFound {len(duplicates)} duplicate images:")
        for dup in duplicates:
            print(f"  - {dup['dishes'][0]} and {dup['dishes'][1]} share:")
            print(f"    {dup['url'][:80]}...")
    else:
        print("\n✅ All dishes have unique images!")
    
    client.close()

if __name__ == "__main__":
    asyncio.run(check_images())
