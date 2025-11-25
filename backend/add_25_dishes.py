from pymongo import MongoClient
from dotenv import load_dotenv
import os
import uuid

load_dotenv()
client = MongoClient(os.getenv('MONGO_URL'))
db = client['test_database']

# 25 new delicious dishes with variety
new_dishes = [
    {
        "id": str(uuid.uuid4()),
        "name": "Pho",
        "description": "Vietnamese noodle soup with aromatic broth, rice noodles, and herbs",
        "image_url": "https://images.unsplash.com/photo-1582878826629-29b7ad1cdc43?w=800",
        "cuisine": "Vietnamese",
        "meal_type": "lunch",
        "tags": ["comfort food", "soup"],
        "dietary_info": [],
        "allergens": ["gluten"],
        "price_range": "$$"
    },
    {
        "id": str(uuid.uuid4()),
        "name": "Pad See Ew",
        "description": "Thai stir-fried wide rice noodles with soy sauce and vegetables",
        "image_url": "https://images.unsplash.com/photo-1559314809-0d155014e29e?w=800",
        "cuisine": "Thai",
        "meal_type": "dinner",
        "tags": ["noodles", "savory"],
        "dietary_info": [],
        "allergens": ["soy", "gluten"],
        "price_range": "$$"
    },
    {
        "id": str(uuid.uuid4()),
        "name": "Shakshuka",
        "description": "Middle Eastern eggs poached in spicy tomato sauce",
        "image_url": "https://images.unsplash.com/photo-1589002860910-3c5e0e0c2c59?w=800",
        "cuisine": "Middle Eastern",
        "meal_type": "breakfast",
        "tags": ["eggs", "spicy"],
        "dietary_info": ["vegetarian"],
        "allergens": ["eggs"],
        "price_range": "$$"
    },
    {
        "id": str(uuid.uuid4()),
        "name": "Chicken Tikka Masala",
        "description": "Creamy tomato curry with tender marinated chicken",
        "image_url": "https://images.unsplash.com/photo-1565557623262-b51c2513a641?w=800",
        "cuisine": "Indian",
        "meal_type": "dinner",
        "tags": ["curry", "spicy"],
        "dietary_info": [],
        "allergens": ["dairy"],
        "price_range": "$$"
    },
    {
        "id": str(uuid.uuid4()),
        "name": "Bibimbap",
        "description": "Korean rice bowl with vegetables, egg, and gochujang",
        "image_url": "https://images.unsplash.com/photo-1553163147-622ab57be1c7?w=800",
        "cuisine": "Korean",
        "meal_type": "lunch",
        "tags": ["rice bowl", "healthy"],
        "dietary_info": [],
        "allergens": ["eggs", "soy"],
        "price_range": "$$"
    },
    {
        "id": str(uuid.uuid4()),
        "name": "Ceviche",
        "description": "Fresh raw fish cured in citrus juice with onions and cilantro",
        "image_url": "https://images.unsplash.com/photo-1579584425555-c3ce17fd4351?w=800",
        "cuisine": "Peruvian",
        "meal_type": "appetizer",
        "tags": ["seafood", "fresh"],
        "dietary_info": [],
        "allergens": ["shellfish"],
        "price_range": "$$$"
    },
    {
        "id": str(uuid.uuid4()),
        "name": "Falafel Wrap",
        "description": "Crispy chickpea fritters with tahini, veggies in pita",
        "image_url": "https://images.unsplash.com/photo-1529006557810-274b9b2fc783?w=800",
        "cuisine": "Middle Eastern",
        "meal_type": "lunch",
        "tags": ["vegetarian", "wrap"],
        "dietary_info": ["vegetarian", "vegan"],
        "allergens": ["gluten"],
        "price_range": "$"
    },
    {
        "id": str(uuid.uuid4()),
        "name": "Lobster Roll",
        "description": "Fresh lobster meat with mayo in a buttered toasted bun",
        "image_url": "https://images.unsplash.com/photo-1625671211456-0a07b2e38e7d?w=800",
        "cuisine": "American",
        "meal_type": "lunch",
        "tags": ["seafood", "sandwich"],
        "dietary_info": [],
        "allergens": ["shellfish", "dairy", "gluten"],
        "price_range": "$$$$"
    },
    {
        "id": str(uuid.uuid4()),
        "name": "Poke Bowl",
        "description": "Hawaiian marinated raw fish over rice with fresh toppings",
        "image_url": "https://images.unsplash.com/photo-1546069901-ba9599a7e63c?w=800",
        "cuisine": "Hawaiian",
        "meal_type": "lunch",
        "tags": ["seafood", "healthy", "rice bowl"],
        "dietary_info": [],
        "allergens": ["soy"],
        "price_range": "$$$"
    },
    {
        "id": str(uuid.uuid4()),
        "name": "Chicken Shawarma",
        "description": "Spiced rotisserie chicken with garlic sauce and pickles",
        "image_url": "https://images.unsplash.com/photo-1585238341710-4805b966b00e?w=800",
        "cuisine": "Middle Eastern",
        "meal_type": "dinner",
        "tags": ["grilled", "wrap"],
        "dietary_info": [],
        "allergens": ["gluten", "dairy"],
        "price_range": "$$"
    },
    {
        "id": str(uuid.uuid4()),
        "name": "Banh Mi",
        "description": "Vietnamese baguette with pork, pickled veggies, and cilantro",
        "image_url": "https://images.unsplash.com/photo-1591814468924-caf88d1232e1?w=800",
        "cuisine": "Vietnamese",
        "meal_type": "lunch",
        "tags": ["sandwich", "savory"],
        "dietary_info": [],
        "allergens": ["gluten"],
        "price_range": "$"
    },
    {
        "id": str(uuid.uuid4()),
        "name": "Paella",
        "description": "Spanish saffron rice with seafood, chicken, and vegetables",
        "image_url": "https://images.unsplash.com/photo-1630752708689-02c8636b9141?w=800",
        "cuisine": "Spanish",
        "meal_type": "dinner",
        "tags": ["rice", "seafood"],
        "dietary_info": [],
        "allergens": ["shellfish"],
        "price_range": "$$$"
    },
    {
        "id": str(uuid.uuid4()),
        "name": "Beef Wellington",
        "description": "Tender beef filet wrapped in puff pastry with mushroom duxelles",
        "image_url": "https://images.unsplash.com/photo-1588168333986-5078d3ae3976?w=800",
        "cuisine": "British",
        "meal_type": "dinner",
        "tags": ["fancy", "beef"],
        "dietary_info": [],
        "allergens": ["gluten", "eggs"],
        "price_range": "$$$$"
    },
    {
        "id": str(uuid.uuid4()),
        "name": "Carbonara",
        "description": "Creamy Italian pasta with eggs, pancetta, and pecorino",
        "image_url": "https://images.unsplash.com/photo-1612874742237-6526221588e3?w=800",
        "cuisine": "Italian",
        "meal_type": "dinner",
        "tags": ["pasta", "creamy"],
        "dietary_info": [],
        "allergens": ["gluten", "eggs", "dairy"],
        "price_range": "$$"
    },
    {
        "id": str(uuid.uuid4()),
        "name": "Dim Sum Dumplings",
        "description": "Steamed Chinese dumplings with pork and shrimp filling",
        "image_url": "https://images.unsplash.com/photo-1563245372-f21724e3856d?w=800",
        "cuisine": "Chinese",
        "meal_type": "appetizer",
        "tags": ["dumplings", "steamed"],
        "dietary_info": [],
        "allergens": ["shellfish", "soy", "gluten"],
        "price_range": "$$"
    },
    {
        "id": str(uuid.uuid4()),
        "name": "Moussaka",
        "description": "Greek layered eggplant casserole with meat and béchamel",
        "image_url": "https://images.unsplash.com/photo-1601050690597-df0568f70950?w=800",
        "cuisine": "Greek",
        "meal_type": "dinner",
        "tags": ["casserole", "comfort food"],
        "dietary_info": [],
        "allergens": ["dairy", "gluten"],
        "price_range": "$$"
    },
    {
        "id": str(uuid.uuid4()),
        "name": "Eggs Benedict",
        "description": "Poached eggs on English muffin with Canadian bacon and hollandaise",
        "image_url": "https://images.unsplash.com/photo-1608039829572-78524f79c3e0?w=800",
        "cuisine": "American",
        "meal_type": "breakfast",
        "tags": ["eggs", "brunch"],
        "dietary_info": [],
        "allergens": ["eggs", "dairy", "gluten"],
        "price_range": "$$$"
    },
    {
        "id": str(uuid.uuid4()),
        "name": "Tandoori Chicken",
        "description": "Marinated chicken cooked in clay oven with yogurt and spices",
        "image_url": "https://images.unsplash.com/photo-1610057099431-d73a1c9d2f2f?w=800",
        "cuisine": "Indian",
        "meal_type": "dinner",
        "tags": ["grilled", "spicy"],
        "dietary_info": [],
        "allergens": ["dairy"],
        "price_range": "$$"
    },
    {
        "id": str(uuid.uuid4()),
        "name": "Crab Cakes",
        "description": "Pan-fried lump crab meat patties with remoulade sauce",
        "image_url": "https://images.unsplash.com/photo-1626200419199-391ae4be7a41?w=800",
        "cuisine": "American",
        "meal_type": "appetizer",
        "tags": ["seafood", "fried"],
        "dietary_info": [],
        "allergens": ["shellfish", "eggs", "gluten"],
        "price_range": "$$$"
    },
    {
        "id": str(uuid.uuid4()),
        "name": "Ramen",
        "description": "Japanese noodle soup with rich broth, pork, and soft-boiled egg",
        "image_url": "https://images.unsplash.com/photo-1557872943-16a5ac26437e?w=800",
        "cuisine": "Japanese",
        "meal_type": "dinner",
        "tags": ["noodles", "soup", "comfort food"],
        "dietary_info": [],
        "allergens": ["gluten", "eggs", "soy"],
        "price_range": "$$"
    },
    {
        "id": str(uuid.uuid4()),
        "name": "Chicken Parmesan",
        "description": "Breaded chicken cutlet with marinara and melted mozzarella",
        "image_url": "https://images.unsplash.com/photo-1632778149955-e80f8ceca2e8?w=800",
        "cuisine": "Italian",
        "meal_type": "dinner",
        "tags": ["fried", "cheesy"],
        "dietary_info": [],
        "allergens": ["gluten", "dairy", "eggs"],
        "price_range": "$$"
    },
    {
        "id": str(uuid.uuid4()),
        "name": "Pulled Pork Sandwich",
        "description": "Slow-cooked BBQ pork with coleslaw on brioche bun",
        "image_url": "https://images.unsplash.com/photo-1619221882133-ce0c95266ef6?w=800",
        "cuisine": "American",
        "meal_type": "lunch",
        "tags": ["BBQ", "sandwich"],
        "dietary_info": [],
        "allergens": ["gluten"],
        "price_range": "$$"
    },
    {
        "id": str(uuid.uuid4()),
        "name": "Miso Soup",
        "description": "Traditional Japanese soup with tofu, seaweed, and green onions",
        "image_url": "https://images.unsplash.com/photo-1606490660249-05f4b15a53c2?w=800",
        "cuisine": "Japanese",
        "meal_type": "appetizer",
        "tags": ["soup", "healthy"],
        "dietary_info": ["vegetarian", "vegan"],
        "allergens": ["soy"],
        "price_range": "$"
    },
    {
        "id": str(uuid.uuid4()),
        "name": "Fish and Chips",
        "description": "Beer-battered fried fish with thick-cut fries and tartar sauce",
        "image_url": "https://images.unsplash.com/photo-1579208570378-8c970854bc23?w=800",
        "cuisine": "British",
        "meal_type": "dinner",
        "tags": ["fried", "seafood"],
        "dietary_info": [],
        "allergens": ["gluten"],
        "price_range": "$$"
    },
    {
        "id": str(uuid.uuid4()),
        "name": "Tiramisu",
        "description": "Italian coffee-flavored dessert with mascarpone and cocoa",
        "image_url": "https://images.unsplash.com/photo-1571877227200-a0d98ea607e9?w=800",
        "cuisine": "Italian",
        "meal_type": "dessert",
        "tags": ["sweet", "coffee"],
        "dietary_info": ["vegetarian"],
        "allergens": ["dairy", "eggs", "gluten"],
        "price_range": "$$"
    }
]

# Insert all dishes
result = db.dishes.insert_many(new_dishes)
print(f"✅ Successfully added {len(result.inserted_ids)} new dishes!")

# Get total count
total = db.dishes.count_documents({})
print(f"📊 Total dishes in database: {total}")

# Show cuisine breakdown
pipeline = [
    {"$group": {"_id": "$cuisine", "count": {"$sum": 1}}},
    {"$sort": {"count": -1}}
]
cuisines = list(db.dishes.aggregate(pipeline))
print("\n🍽️ Cuisine breakdown:")
for c in cuisines:
    print(f"  {c['_id']}: {c['count']} dishes")
