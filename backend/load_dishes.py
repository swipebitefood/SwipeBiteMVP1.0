import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
import os
from dotenv import load_dotenv
from pathlib import Path

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# MongoDB connection
mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

dishes_data = [
  {
    "id": "1",
    "name": "Margherita Pizza",
    "description": "Margherita Pizza is a lunch-friendly japanese dish served in a modern, casual style.",
    "cuisine": "Japanese",
    "meal_type": "lunch",
    "tags": ["japanese", "lunch", "shareable", "healthy", "quick", "kid-friendly"],
    "image_url": "https://images.unsplash.com/photo-1574071318508-1cdbab80d002",
    "dietary_info": [],
    "price_range": "$$",
    "recipe_url": "https://example.com/recipes/margherita-pizza",
    "grocery_url": "https://example.com/grocery/margherita-pizza",
    "restaurant_url": "https://example.com/restaurants/margherita-pizza"
  },
  {
    "id": "2",
    "name": "Spicy Tuna Roll",
    "description": "Spicy Tuna Roll is a dinner-friendly indian dish served in a modern, casual style.",
    "cuisine": "Indian",
    "meal_type": "dinner",
    "tags": ["indian", "dinner", "healthy", "low-carb", "spicy", "comfort-food"],
    "image_url": "https://images.unsplash.com/photo-1579584425555-c3ce17fd4351",
    "dietary_info": [],
    "price_range": "$$",
    "recipe_url": "https://example.com/recipes/spicy-tuna-roll",
    "grocery_url": "https://example.com/grocery/spicy-tuna-roll",
    "restaurant_url": "https://example.com/restaurants/spicy-tuna-roll"
  },
  {
    "id": "3",
    "name": "Chicken Tikka Masala",
    "description": "Chicken Tikka Masala is a snack-friendly mexican dish served in a modern, casual style.",
    "cuisine": "Mexican",
    "meal_type": "snack",
    "tags": ["mexican", "snack", "healthy", "kid-friendly", "comfort-food", "quick"],
    "image_url": "https://images.unsplash.com/photo-1565557623262-b51c2513a641",
    "dietary_info": [],
    "price_range": "$$",
    "recipe_url": "https://example.com/recipes/chicken-tikka-masala",
    "grocery_url": "https://example.com/grocery/chicken-tikka-masala",
    "restaurant_url": "https://example.com/restaurants/chicken-tikka-masala"
  },
  {
    "id": "4",
    "name": "Veggie Burrito",
    "description": "Veggie Burrito is a dessert-friendly american dish served in a modern, casual style.",
    "cuisine": "American",
    "meal_type": "dessert",
    "tags": ["american", "dessert", "shareable", "comfort-food", "spicy", "quick"],
    "image_url": "https://images.unsplash.com/photo-1626700051175-6818013e1d4f",
    "dietary_info": ["vegetarian"],
    "price_range": "$$",
    "recipe_url": "https://example.com/recipes/veggie-burrito",
    "grocery_url": "https://example.com/grocery/veggie-burrito",
    "restaurant_url": "https://example.com/restaurants/veggie-burrito"
  },
  {
    "id": "5",
    "name": "Classic Cheeseburger",
    "description": "Classic Cheeseburger is a breakfast-friendly thai dish served in a modern, casual style.",
    "cuisine": "Thai",
    "meal_type": "breakfast",
    "tags": ["thai", "breakfast", "vegetarian", "healthy", "quick", "high-protein"],
    "image_url": "https://images.unsplash.com/photo-1568901346375-23c9450c58cd",
    "dietary_info": [],
    "price_range": "$$",
    "recipe_url": "https://example.com/recipes/classic-cheeseburger",
    "grocery_url": "https://example.com/grocery/classic-cheeseburger",
    "restaurant_url": "https://example.com/restaurants/classic-cheeseburger"
  }
]

# Continue with all 100 dishes - I'll add them in the actual implementation
# For now, generating sample image URLs from Unsplash

async def load_all_dishes():
    # Clear existing dishes
    await db.dishes.delete_many({})
    print("Cleared existing dishes")
    
    # Insert new dishes
    await db.dishes.insert_many(dishes_data)
    print(f"Loaded {len(dishes_data)} dishes")

if __name__ == "__main__":
    asyncio.run(load_all_dishes())
