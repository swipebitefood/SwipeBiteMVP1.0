from fastapi import FastAPI, APIRouter, HTTPException, Depends, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
import os
import logging
from pathlib import Path
from pydantic import BaseModel, Field, EmailStr
from typing import List, Optional
import uuid
from datetime import datetime, timedelta
from passlib.context import CryptContext
import jwt
import requests
from bson import ObjectId
import time
import httpx
import asyncio

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# MongoDB connection with error handling
mongo_url = os.getenv('MONGO_URL')
if not mongo_url:
    logger.error("❌ MONGO_URL environment variable is not set")
    raise ValueError("MONGO_URL environment variable is required")

db_name = os.getenv('DB_NAME')
if not db_name:
    logger.error("❌ DB_NAME environment variable is not set")
    raise ValueError("DB_NAME environment variable is required")

try:
    client = AsyncIOMotorClient(mongo_url, serverSelectionTimeoutMS=5000)
    db = client[db_name]
    logger.info(f"✅ MongoDB connection configured for database: {db_name}")
except Exception as e:
    logger.error(f"❌ Failed to connect to MongoDB: {e}")
    raise

# Security
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
SECRET_KEY = os.getenv("SECRET_KEY", "your-secret-key-change-in-production-CHANGEME")
ALGORITHM = "HS256"

# API Usage Tracking Collections
api_usage_collection = db["api_usage"]
recipe_cache_collection = db["recipe_cache"]
restaurant_cache_collection = db["restaurant_cache"]

# API Usage Tracking Functions
async def track_api_call(api_name: str, endpoint: str, success: bool = True):
    """Track API calls for monitoring usage"""
    today = datetime.utcnow().strftime("%Y-%m-%d")
    try:
        await api_usage_collection.update_one(
            {"date": today, "api": api_name},
            {
                "$inc": {
                    "total_calls": 1,
                    "successful_calls": 1 if success else 0,
                    "failed_calls": 0 if success else 1
                },
                "$set": {"last_call": datetime.utcnow()},
                "$push": {"endpoints": {"endpoint": endpoint, "timestamp": datetime.utcnow(), "success": success}}
            },
            upsert=True
        )
        logger.info(f"📊 API Call Tracked: {api_name} - {endpoint}")
    except Exception as e:
        logger.error(f"Failed to track API call: {e}")
ACCESS_TOKEN_EXPIRE_MINUTES = 30 * 24 * 60  # 30 days

security = HTTPBearer()

# API Keys - load from environment variables
RAPIDAPI_KEY = os.getenv("RAPIDAPI_KEY", "")
FOURSQUARE_API_KEY = os.getenv("FOURSQUARE_API_KEY", "")
GOOGLE_PLACES_KEY = os.getenv("GOOGLE_PLACES_KEY", "")
YELP_BEARER_TOKEN = os.getenv("YELP_BEARER_TOKEN", "")
SPOONACULAR_API_KEY = os.getenv("SPOONACULAR_API_KEY", "")

# Cache for Spoonacular images (in-memory for session)
spoonacular_image_cache = {}

# Cache for enhanced images (48-hour TTL)
enhanced_image_cache = {}
enhanced_image_cache_timestamps = {}

# Cache for Yelp results (60 minute TTL)
yelp_cache = {}
yelp_cache_timestamps = {}

async def fetch_foodish_image_async(dish_name: str) -> Optional[dict]:
    """Fetch free, authentic dish photo from Foodish API (primary source - no key needed!)"""
    try:
        # Foodish API uses simplified dish categories
        # Map common dish names to Foodish categories
        dish_lower = dish_name.lower()
        
        # Category mapping for better results
        category_map = {
            "pizza": "pizza",
            "burger": "burger",
            "biryani": "biryani",
            "pasta": "pasta",
            "rice": "rice",
            "dosa": "dosa",
            "idli": "idli",
            "samosa": "samosa",
        }
        
        # Find category or use first word
        category = None
        for key, value in category_map.items():
            if key in dish_lower:
                category = value
                break
        
        if not category:
            # Use first word as category (e.g., "Chicken Tacos" → "chicken")
            category = dish_name.split()[0].lower()
        
        async with httpx.AsyncClient(timeout=2.0) as client:
            # Foodish API endpoint
            response = await client.get(f"https://foodish-api.com/api/images/{category}")
            
            if response.status_code == 200:
                data = response.json()
                image_url = data.get("image", "")
                if image_url:
                    logger.info(f"✅ Foodish photo: {dish_name} (category: {category})")
                    return {
                        "url": image_url,
                        "source": "Foodish",
                        "credit": "Photo: Foodish"
                    }
    except Exception as e:
        logger.warning(f"Foodish failed for {dish_name}: {str(e)}")
    
    return None

async def fetch_spoonacular_image_async(dish_name: str) -> Optional[dict]:
    """Fetch professional dish photo from Spoonacular API - PRIMARY SOURCE (95% hit rate!)"""
    if not SPOONACULAR_API_KEY:
        return None
    
    try:
        async with httpx.AsyncClient(timeout=3.0) as client:
            response = await client.get(
                "https://api.spoonacular.com/recipes/complexSearch",
                params={
                    "query": dish_name,
                    "number": 1,  # Only fetch #1 result (best match)
                    "addRecipeInformation": "true",
                    "apiKey": SPOONACULAR_API_KEY
                }
            )
            
            if response.status_code == 200:
                data = response.json()
                if data.get("results") and len(data["results"]) > 0:
                    image_url = data["results"][0].get("image", "")
                    if image_url:
                        # Upgrade to highest resolution available
                        image_url = image_url.replace("-312x231", "-636x393").replace("-556x370", "-636x393")
                        logger.info(f"✅ Spoonacular #1 result: {dish_name}")
                        return {
                            "url": image_url,
                            "source": "Spoonacular",
                            "credit": "Photo: Spoonacular"
                        }
    except Exception as e:
        logger.warning(f"Spoonacular failed for {dish_name}: {str(e)}")
    
    return None

async def fetch_yelp_image_async(dish_name: str, latitude: float = None, longitude: float = None) -> Optional[dict]:
    """Fetch real restaurant photo from Yelp - searches for restaurants serving that dish"""
    if not YELP_BEARER_TOKEN:
        return None
    
    try:
        # Use default location if not provided (San Francisco)
        lat = latitude if latitude else 37.7749
        lng = longitude if longitude else -122.4194
        
        async with httpx.AsyncClient(timeout=3.0) as client:
            # Search for restaurants/food with this dish
            response = await client.get(
                "https://api.yelp.com/v3/businesses/search",
                params={
                    "term": f"{dish_name} restaurant",
                    "latitude": lat,
                    "longitude": lng,
                    "limit": 10,
                    "sort_by": "rating",
                    "categories": "restaurants,food"
                },
                headers={"Authorization": f"Bearer {YELP_BEARER_TOKEN}"}
            )
            
            if response.status_code == 200:
                data = response.json()
                businesses = data.get("businesses", [])
                
                # Find first business with photos (prioritize high ratings but accept any)
                for business in businesses:
                    photos = business.get("image_url")  # Try image_url first
                    if not photos:
                        photos = business.get("photos", [])
                        if photos and len(photos) > 0:
                            photos = photos[0]
                    
                    if photos:
                        rating = business.get("rating", 0)
                        logger.info(f"🍽️ YELP HIT: {dish_name} from {business.get('name')} ({rating}⭐)")
                        return {
                            "url": photos,
                            "source": "Yelp",
                            "credit": f"Photo: Yelp - {business.get('name', 'Restaurant')}",
                            "restaurant": business.get("name", "")
                        }
    except Exception as e:
        logger.warning(f"Yelp photo failed for {dish_name}: {str(e)}")
    
    return None

async def get_enhanced_dish_image(dish_name: str, fallback_url: str, latitude: float = None, longitude: float = None) -> dict:
    """
    Fetch enhanced dish image with NEW strict priority system:
    1. Spoonacular (professional recipe images - ALWAYS BEST, 95% hit rate!)
    2. Yelp (real local restaurant photos for that dish)
    3. Foodish (generic fallback only)
    
    NEVER uses Unsplash. Caches results for 48 hours.
    """
    cache_key = f"{dish_name}_{latitude}_{longitude}"
    
    # Check 48-hour cache
    if cache_key in enhanced_image_cache:
        cache_time = enhanced_image_cache_timestamps.get(cache_key, 0)
        if time.time() - cache_time < 172800:  # 48 hours
            return enhanced_image_cache[cache_key]
    
    # Run all three API calls in parallel for speed
    spoonacular_task = fetch_spoonacular_image_async(dish_name)
    yelp_task = fetch_yelp_image_async(dish_name, latitude, longitude)
    foodish_task = fetch_foodish_image_async(dish_name)
    
    # Wait for all three with timeout
    try:
        spoonacular_result, yelp_result, foodish_result = await asyncio.gather(
            spoonacular_task,
            yelp_task,
            foodish_task,
            return_exceptions=True
        )
        
        # Priority 1: Spoonacular (professional, exact dish photos - ALWAYS FIRST!)
        if spoonacular_result and isinstance(spoonacular_result, dict):
            result = spoonacular_result
            logger.info(f"🎯 SPOONACULAR HIT: {dish_name}")
        # Priority 2: Yelp (real local restaurant photos)
        elif yelp_result and isinstance(yelp_result, dict):
            result = yelp_result
            logger.info(f"🍽️ YELP FALLBACK: {dish_name}")
        # Priority 3: Foodish (generic fallback)
        elif foodish_result and isinstance(foodish_result, dict):
            result = foodish_result
            logger.info(f"📦 FOODISH FALLBACK: {dish_name}")
        # Final fallback to original image (should rarely happen)
        else:
            result = {
                "url": fallback_url,
                "source": "Generic",
                "credit": ""
            }
            logger.warning(f"⚠️ GENERIC FALLBACK: {dish_name}")
        
        # Cache the result for 48 hours
        enhanced_image_cache[cache_key] = result
        enhanced_image_cache_timestamps[cache_key] = time.time()
        
        return result
        
    except Exception as e:
        logger.error(f"Enhanced image fetch failed for {dish_name}: {str(e)}")
        return {
            "url": fallback_url,
            "source": "Generic",
            "credit": ""
        }

def fetch_spoonacular_image(dish_name: str, fallback_url: str) -> str:
    """Legacy sync function - kept for backward compatibility"""
    if dish_name in spoonacular_image_cache:
        return spoonacular_image_cache[dish_name]
    
    try:
        if not SPOONACULAR_API_KEY:
            spoonacular_image_cache[dish_name] = fallback_url
            return fallback_url
        
        response = requests.get(
            "https://api.spoonacular.com/recipes/complexSearch",
            params={
                "query": dish_name,
                "number": 1,
                "addRecipeInformation": "true",
                "apiKey": SPOONACULAR_API_KEY
            },
            timeout=2.0
        )
        
        if response.status_code == 200:
            data = response.json()
            if data.get("results") and len(data["results"]) > 0:
                image_url = data["results"][0].get("image", "")
                if image_url:
                    image_url = image_url.replace("-312x231", "-636x393")
                    spoonacular_image_cache[dish_name] = image_url
                    return image_url
        
        spoonacular_image_cache[dish_name] = fallback_url
        return fallback_url
        
    except Exception as e:
        spoonacular_image_cache[dish_name] = fallback_url
        return fallback_url

# Create the main app without a prefix
app = FastAPI()

# Create a router with the /api prefix
api_router = APIRouter(prefix="/api")

# Models
class UserRegister(BaseModel):
    email: EmailStr
    password: str
    name: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserPreferences(BaseModel):
    cuisines: List[str] = []
    dietary_restrictions: List[str] = []
    allergies: List[str] = []
    meal_types: List[str] = []

class User(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    email: EmailStr
    name: str
    hashed_password: str
    preferences: UserPreferences = Field(default_factory=UserPreferences)
    created_at: datetime = Field(default_factory=datetime.utcnow)

class Token(BaseModel):
    access_token: str
    token_type: str

class Dish(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    name: str
    description: str
    image_url: str
    cuisine: str
    meal_type: str
    tags: List[str] = []
    dietary_info: List[str] = []
    spoonacular_id: Optional[int] = None
    price_range: str = "$$"  # $, $$, $$$, $$$$
    recipe_url: Optional[str] = None
    grocery_url: Optional[str] = None
    restaurant_url: Optional[str] = None
    closest_restaurant_distance: Optional[float] = None  # Distance in miles

class FavoriteCreate(BaseModel):
    dish_id: str
    action: str  # "cook" or "eat"

class Favorite(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    user_id: str
    dish_id: str
    action: str
    restaurant_id: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)

class TokenResponse(BaseModel):
    access_token: str
    token_type: str

# Helper functions
def verify_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password):
    return pwd_context.hash(password)

def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

async def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)):
    try:
        token = credentials.credentials
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id: str = payload.get("sub")
        if user_id is None:
            raise HTTPException(status_code=401, detail="Invalid authentication credentials")
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Could not validate credentials")
    except Exception as e:
        raise HTTPException(status_code=401, detail="Could not validate credentials")
    
    user = await db.users.find_one({"id": user_id})
    if user is None:
        raise HTTPException(status_code=401, detail="User not found")
    return User(**user)

# Auth endpoints
@api_router.post("/auth/register", response_model=Token)
async def register(user_data: UserRegister):
    # Check if user exists
    existing_user = await db.users.find_one({"email": user_data.email})
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    # Create new user
    user = User(
        email=user_data.email,
        name=user_data.name,
        hashed_password=get_password_hash(user_data.password)
    )
    await db.users.insert_one(user.dict())
    
    # Create access token
    access_token = create_access_token(data={"sub": user.id})
    return {"access_token": access_token, "token_type": "bearer"}

@api_router.post("/auth/login", response_model=Token)
async def login(user_data: UserLogin):
    user = await db.users.find_one({"email": user_data.email})
    if not user or not verify_password(user_data.password, user["hashed_password"]):
        raise HTTPException(status_code=401, detail="Incorrect email or password")
    
    access_token = create_access_token(data={"sub": user["id"]})
    return {"access_token": access_token, "token_type": "bearer"}

@api_router.get("/auth/me")
async def get_me(current_user: User = Depends(get_current_user)):
    return {
        "id": current_user.id,
        "email": current_user.email,
        "name": current_user.name,
        "preferences": current_user.preferences
    }

@api_router.put("/auth/preferences")
async def update_preferences(preferences: UserPreferences, current_user: User = Depends(get_current_user)):
    await db.users.update_one(
        {"id": current_user.id},
        {"$set": {"preferences": preferences.dict()}}
    )
    return {"message": "Preferences updated successfully"}

# Dishes endpoints
@api_router.get("/dishes", response_model=List[Dish])
async def get_dishes(
    cuisine: Optional[str] = None,
    meal_type: Optional[str] = None,
    dietary: Optional[str] = None,
    latitude: Optional[float] = None,
    longitude: Optional[float] = None,
    maxDistance: Optional[float] = None,
    excludeDairy: bool = False,
    excludeEggs: bool = False,
    excludeNuts: bool = False,
    excludeShellfish: bool = False,
    excludeGluten: bool = False,
    excludeSoy: bool = False,
    current_user: User = Depends(get_current_user)
):
    import random
    
    query = {}  # Show all dishes
    if cuisine:
        query["cuisine"] = cuisine
    if meal_type:
        # Treat lunch and dinner as universal/interchangeable
        if meal_type.lower() in ['lunch', 'dinner']:
            query["meal_type"] = {"$in": ['lunch', 'dinner']}
        else:
            query["meal_type"] = meal_type
    if dietary:
        query["dietary_info"] = {"$in": [dietary]}
    
    # Fetch all matching dishes (up to 200)
    dishes = await db.dishes.find(query).to_list(200)
    logger.info(f"📊 Fetched {len(dishes)} dishes from database. Query: {query}")
    logger.info(f"📊 Filter params - excludeDairy:{excludeDairy} (type:{type(excludeDairy)}), excludeEggs:{excludeEggs} (type:{type(excludeEggs)}), excludeNuts:{excludeNuts}, excludeShellfish:{excludeShellfish}, excludeGluten:{excludeGluten}, excludeSoy:{excludeSoy}")
    
    # Filter dishes based on allergen exclusions
    if any([excludeDairy, excludeEggs, excludeNuts, excludeShellfish, excludeGluten, excludeSoy]):
        allergen_map = {
            'dairy': excludeDairy,
            'eggs': excludeEggs,
            'nuts': excludeNuts,
            'shellfish': excludeShellfish,
            'gluten': excludeGluten,
            'soy': excludeSoy
        }
        
        logger.info(f"🚨 Allergen filter active: {allergen_map}")
        logger.info(f"🚨 Total dishes before filtering: {len(dishes)}")
        
        filtered_dishes = []
        for dish in dishes:
            allergens = dish.get('allergens', [])
            # Check if dish contains any excluded allergens
            has_excluded_allergen = any(
                allergen in allergens for allergen, excluded in allergen_map.items() if excluded
            )
            if not has_excluded_allergen:
                filtered_dishes.append(dish)
            else:
                logger.info(f"🚫 Excluded {dish['name']} - contains allergens: {allergens}")
        
        logger.info(f"✅ Filtered {len(dishes)} dishes to {len(filtered_dishes)} after excluding allergens")
        dishes = filtered_dishes
    
    # If location and distance filter are provided, filter dishes by restaurant availability
    if latitude is not None and longitude is not None and maxDistance:
        logger.info(f"Filtering dishes by restaurant availability within {maxDistance} miles")
        maxDistanceKm = maxDistance * 1.60934  # Convert miles to km
        
        # Fetch distances concurrently for better performance
        import asyncio
        tasks = [get_closest_restaurant_distance(dish, latitude, longitude, maxDistanceKm) for dish in dishes]
        distances = await asyncio.gather(*tasks)
        
        # Filter dishes that have restaurants within range
        available_dishes = []
        for dish, distance in zip(dishes, distances):
            if distance is not None and distance <= maxDistance:
                dish['closest_restaurant_distance'] = distance  # Distance in miles
                available_dishes.append(dish)
        
        logger.info(f"Found {len(available_dishes)}/{len(dishes)} dishes with nearby restaurants")
        dishes = available_dishes
    
    # Randomize the order every time
    random.shuffle(dishes)
    
    # Return dishes with existing high-quality Unsplash images
    # (Spoonacular images not needed here - we use them for restaurant photos instead)
    return [Dish(**dish) for dish in dishes]


async def check_restaurant_availability(dish: dict, latitude: float, longitude: float, maxDistanceKm: float) -> bool:
    """Check if a dish has restaurants available within the specified distance"""
    try:
        if not GOOGLE_PLACES_KEY:
            return True  # If no API key, show all dishes
        
        from math import radians, cos, sin, asin, sqrt
        
        def haversine(lon1, lat1, lon2, lat2):
            """Calculate distance between two points in meters"""
            lon1, lat1, lon2, lat2 = map(radians, [lon1, lat1, lon2, lat2])
            dlon = lon2 - lon1
            dlat = lat2 - lat1
            a = sin(dlat/2)**2 + cos(lat1) * cos(lat2) * sin(dlon/2)**2
            c = 2 * asin(sqrt(a))
            r = 6371000  # Radius of earth in meters
            return c * r
        
        # Search for restaurants serving this dish
        search_text = f"{dish['name']} restaurant"
        
        headers = {
            "Content-Type": "application/json",
            "X-Goog-Api-Key": GOOGLE_PLACES_KEY,
            "X-Goog-FieldMask": "places.id,places.displayName,places.location"
        }
        
        body = {
            "textQuery": search_text,
            "locationBias": {
                "circle": {
                    "center": {
                        "latitude": latitude,
                        "longitude": longitude
                    },
                    "radius": min(maxDistanceKm * 1000, 8000.0)  # Convert km to meters, max 8km
                }
            },
            "maxResultCount": 3  # Only need to check if ANY restaurants exist
        }
        
        response = requests.post(
            "https://places.googleapis.com/v1/places:searchText",
            headers=headers,
            json=body,
            timeout=5
        )
        
        if response.status_code == 200:
            data = response.json()
            places = data.get("places", [])
            
            # Check if any restaurant is within the distance
            for place in places:
                location = place.get("location", {})
                place_lat = location.get("latitude")
                place_lng = location.get("longitude")
                
                if place_lat and place_lng:
                    distance = haversine(longitude, latitude, place_lng, place_lat)
                    distance_km = distance / 1000
                    
                    if distance_km <= maxDistanceKm:
                        return True  # Found at least one restaurant within range
            
            return False  # No restaurants found within range
        else:
            # API error, include the dish anyway
            return True
            
    except Exception as e:
        logger.warning(f"Error checking restaurant availability for {dish['name']}: {str(e)}")
        return True  # On error, include the dish


async def get_closest_restaurant_distance(dish: dict, latitude: float, longitude: float, maxDistanceKm: float) -> Optional[float]:
    """Get the distance to the closest restaurant serving this dish (in miles)"""
    try:
        if not YELP_BEARER_TOKEN:
            return None
        
        from math import radians, cos, sin, asin, sqrt
        
        def haversine(lon1, lat1, lon2, lat2):
            """Calculate distance between two points in meters"""
            lon1, lat1, lon2, lat2 = map(radians, [lon1, lat1, lon2, lat2])
            dlon = lon2 - lon1
            dlat = lat2 - lat1
            a = sin(dlat/2)**2 + cos(lat1) * cos(lat2) * sin(dlon/2)**2
            c = 2 * asin(sqrt(a))
            r = 6371000  # Radius of earth in meters
            return c * r
        
        # Use Yelp API to search for restaurants with async HTTP
        import httpx
        headers = {"Authorization": f"Bearer {YELP_BEARER_TOKEN}"}
        params = {
            "term": dish['name'],
            "latitude": latitude,
            "longitude": longitude,
            "radius": int(min(maxDistanceKm * 1000, 40000)),  # Yelp max is 40km
            "categories": "restaurants",
            "limit": 10,
            "sort_by": "distance"
        }
        
        async with httpx.AsyncClient(timeout=5.0) as client:
            response = await client.get(
                "https://api.yelp.com/v3/businesses/search",
                headers=headers,
                params=params
            )
        
        if response.status_code == 200:
            data = response.json()
            businesses = data.get("businesses", [])
            
            if businesses:
                # Return distance of the first (closest) restaurant in miles
                closest_business = businesses[0]
                distance_meters = closest_business.get("distance", 0)
                distance_miles = (distance_meters / 1000) * 0.621371  # Convert m to km to miles
                return round(distance_miles, 1)
            
            return None  # No restaurants found
        else:
            return None
            
    except Exception as e:
        logger.warning(f"Error getting closest restaurant distance for {dish['name']}: {str(e)}")
        return None

@api_router.get("/dishes/{dish_id}")
async def get_dish(dish_id: str, current_user: User = Depends(get_current_user)):
    dish = await db.dishes.find_one({"id": dish_id})
    if not dish:
        raise HTTPException(status_code=404, detail="Dish not found")
    return Dish(**dish)

def get_recipe_by_name(dish_name: str):
    """Get recipe details for a dish - now imports from recipes_data.py"""
    from recipes_data import RECIPES
    recipes = RECIPES
    
    # Fallback recipes dictionary for any dishes not in main RECIPES
    fallback_recipes = {
        "Margherita Pizza": {
            "ingredients": [
                "1 lb pizza dough",
                "1 cup crushed San Marzano tomatoes",
                "8 oz fresh mozzarella cheese, sliced",
                "Fresh basil leaves",
                "2 tbsp extra virgin olive oil",
                "2 cloves garlic, minced",
                "Salt to taste",
                "Black pepper to taste"
            ],
            "instructions": [
                "Preheat oven to 475°F (245°C). If you have a pizza stone, place it in the oven.",
                "Roll out pizza dough on a floured surface to your desired thickness (about 12 inches).",
                "Mix crushed tomatoes with minced garlic, salt, and pepper for the sauce.",
                "Spread tomato sauce evenly over the dough, leaving a 1-inch border for the crust.",
                "Arrange mozzarella slices evenly across the pizza.",
                "Drizzle with olive oil and add a pinch of salt.",
                "Bake for 12-15 minutes until crust is golden and cheese is bubbly.",
                "Remove from oven and immediately top with fresh basil leaves.",
                "Let cool for 2-3 minutes, then slice and serve hot."
            ],
            "servings": 4,
            "readyInMinutes": 25,
            "difficulty": "Easy",
            "calories": 280
        },
        "Spicy Tuna Roll": {
            "ingredients": [
                "2 cups sushi rice",
                "8 oz sushi-grade tuna, diced",
                "2 tbsp sriracha mayo",
                "1 tbsp soy sauce",
                "4 nori sheets",
                "1 cucumber, julienned",
                "1 avocado, sliced",
                "Sesame seeds for garnish",
                "Rice vinegar",
                "Pickled ginger and wasabi for serving"
            ],
            "instructions": [
                "Cook sushi rice according to package directions. Season with rice vinegar while warm.",
                "Mix diced tuna with sriracha mayo and soy sauce in a bowl.",
                "Place nori sheet on bamboo rolling mat, shiny side down.",
                "Spread rice evenly over nori, leaving 1 inch at the top.",
                "Add spicy tuna, cucumber, and avocado in a line across the center.",
                "Using the mat, roll tightly from bottom to top, sealing with water.",
                "Cut roll into 8 pieces using a sharp, wet knife.",
                "Sprinkle with sesame seeds.",
                "Serve with soy sauce, pickled ginger, and wasabi."
            ],
            "servings": 4,
            "readyInMinutes": 30,
            "difficulty": "Medium",
            "calories": 320
        },
        "Chicken Tikka Masala": {
            "ingredients": [
                "1.5 lbs boneless chicken thighs, cubed",
                "1 cup plain yogurt",
                "2 tbsp tikka masala spice mix",
                "1 large onion, diced",
                "4 cloves garlic, minced",
                "1 tbsp ginger, grated",
                "1 can (14 oz) crushed tomatoes",
                "1 cup heavy cream",
                "2 tbsp vegetable oil",
                "Fresh cilantro for garnish",
                "Cooked basmati rice for serving"
            ],
            "instructions": [
                "Marinate chicken in yogurt and 1 tbsp spice mix for 30 minutes (or overnight).",
                "Heat oil in a large skillet over medium-high heat.",
                "Cook chicken until browned, about 5 minutes. Remove and set aside.",
                "In the same pan, sauté onions until soft, about 5 minutes.",
                "Add garlic, ginger, and remaining spice mix. Cook for 1 minute.",
                "Add crushed tomatoes and simmer for 10 minutes.",
                "Stir in heavy cream and return chicken to pan.",
                "Simmer for 15 minutes until chicken is cooked through.",
                "Garnish with fresh cilantro and serve over basmati rice."
            ],
            "servings": 6,
            "readyInMinutes": 45,
            "difficulty": "Medium",
            "calories": 420
        },
        "Classic Cheeseburger": {
            "ingredients": [
                "1 lb ground beef (80/20)",
                "4 burger buns",
                "4 slices cheddar cheese",
                "Lettuce leaves",
                "2 tomatoes, sliced",
                "1 onion, sliced",
                "Pickles",
                "Ketchup, mustard, mayo",
                "Salt and pepper"
            ],
            "instructions": [
                "Form ground beef into 4 equal patties, season with salt and pepper.",
                "Heat grill or skillet to medium-high heat.",
                "Cook patties for 4-5 minutes per side for medium.",
                "Add cheese slices in the last minute of cooking.",
                "Toast burger buns on the grill for 1 minute.",
                "Spread condiments on buns.",
                "Assemble: bottom bun, lettuce, patty with cheese, tomato, onion, pickles, top bun.",
                "Serve immediately with fries."
            ],
            "servings": 4,
            "readyInMinutes": 20,
            "difficulty": "Easy",
            "calories": 550
        },
        "Caesar Salad": {
            "ingredients": [
                "1 large romaine lettuce head, chopped",
                "1 cup croutons",
                "1/2 cup parmesan cheese, grated",
                "For dressing: 2 garlic cloves, 2 anchovies, 1 egg yolk",
                "2 tbsp lemon juice",
                "1 tsp Dijon mustard",
                "1/2 cup olive oil",
                "Salt and pepper"
            ],
            "instructions": [
                "Make dressing: blend garlic, anchovies, egg yolk, lemon juice, and mustard.",
                "Slowly drizzle in olive oil while blending until emulsified.",
                "Season with salt and pepper.",
                "Toss chopped romaine with dressing until well coated.",
                "Add croutons and parmesan cheese.",
                "Toss gently and serve immediately."
            ],
            "servings": 4,
            "readyInMinutes": 15,
            "difficulty": "Easy",
            "calories": 220
        },
        "Pad Thai": {
            "ingredients": [
                "8 oz rice noodles",
                "8 oz shrimp or chicken",
                "2 eggs",
                "3 tbsp fish sauce",
                "2 tbsp tamarind paste",
                "2 tbsp brown sugar",
                "2 cloves garlic, minced",
                "Bean sprouts, peanuts, lime wedges",
                "Green onions, cilantro"
            ],
            "instructions": [
                "Soak rice noodles in warm water for 30 minutes, then drain.",
                "Mix fish sauce, tamarind paste, and brown sugar for sauce.",
                "Heat wok with oil, cook protein until done. Set aside.",
                "Scramble eggs in the wok, then push to the side.",
                "Add garlic, noodles, and sauce. Stir-fry for 3-4 minutes.",
                "Add protein back, toss everything together.",
                "Serve topped with bean sprouts, peanuts, lime, green onions, and cilantro."
            ],
            "servings": 4,
            "readyInMinutes": 35,
            "difficulty": "Medium",
            "calories": 380
        },
        "Grilled Salmon": {
            "ingredients": [
                "4 salmon fillets (6 oz each)",
                "2 tbsp olive oil",
                "2 lemons (one for marinade, one for serving)",
                "3 cloves garlic, minced",
                "Fresh dill",
                "Salt and pepper",
                "Asparagus or green beans for sides"
            ],
            "instructions": [
                "Marinate salmon with olive oil, lemon juice, garlic, dill, salt, and pepper for 15 minutes.",
                "Preheat grill to medium-high heat.",
                "Place salmon skin-side down on grill.",
                "Cook for 5-6 minutes, then carefully flip.",
                "Cook for another 4-5 minutes until fish flakes easily.",
                "Remove from grill and let rest for 2 minutes.",
                "Serve with fresh lemon wedges and grilled vegetables."
            ],
            "servings": 4,
            "readyInMinutes": 25,
            "difficulty": "Easy",
            "calories": 350
        },
        "Avocado Toast": {
            "ingredients": [
                "4 slices sourdough bread",
                "2 ripe avocados",
                "2 eggs (optional)",
                "Cherry tomatoes, halved",
                "Red pepper flakes",
                "Lemon juice",
                "Extra virgin olive oil",
                "Salt and pepper",
                "Everything bagel seasoning"
            ],
            "instructions": [
                "Toast sourdough bread until golden brown.",
                "Mash avocados with lemon juice, salt, and pepper.",
                "Spread avocado mixture generously on toast.",
                "If adding eggs, poach or fry them to your liking.",
                "Top with cherry tomatoes and egg if desired.",
                "Drizzle with olive oil.",
                "Sprinkle with red pepper flakes and everything bagel seasoning.",
                "Serve immediately."
            ],
            "servings": 2,
            "readyInMinutes": 10,
            "difficulty": "Easy",
            "calories": 280
        },
        "Pancakes with Syrup": {
            "ingredients": [
                "2 cups all-purpose flour",
                "2 tbsp sugar",
                "2 tsp baking powder",
                "1/2 tsp salt",
                "2 eggs",
                "1 3/4 cups milk",
                "4 tbsp melted butter",
                "Maple syrup and butter for serving",
                "Fresh berries (optional)"
            ],
            "instructions": [
                "Mix flour, sugar, baking powder, and salt in a bowl.",
                "In another bowl, whisk eggs, milk, and melted butter.",
                "Pour wet ingredients into dry ingredients, mix until just combined (lumps are okay).",
                "Heat griddle or pan over medium heat, lightly grease.",
                "Pour 1/4 cup batter for each pancake.",
                "Cook until bubbles form on surface, then flip.",
                "Cook another 1-2 minutes until golden.",
                "Serve hot with maple syrup, butter, and berries."
            ],
            "servings": 4,
            "readyInMinutes": 20,
            "difficulty": "Easy",
            "calories": 320
        },
        "BBQ Ribs": {
            "ingredients": [
                "2 racks baby back ribs",
                "1 cup BBQ rub (paprika, brown sugar, garlic powder, etc.)",
                "2 cups BBQ sauce",
                "1/4 cup apple cider vinegar",
                "Coleslaw for serving"
            ],
            "instructions": [
                "Remove membrane from back of ribs.",
                "Coat ribs generously with BBQ rub, let sit for 30 minutes.",
                "Preheat oven to 275°F.",
                "Wrap ribs in foil and bake for 2.5-3 hours.",
                "Remove from oven, unwrap, and brush with BBQ sauce.",
                "Grill or broil for 5-10 minutes to caramelize sauce.",
                "Brush with more sauce and serve with coleslaw."
            ],
            "servings": 4,
            "readyInMinutes": 180,
            "difficulty": "Medium",
            "calories": 650
        },
        "Spaghetti Carbonara": {
            "ingredients": [
                "1 lb spaghetti",
                "6 oz pancetta or bacon, diced",
                "4 egg yolks",
                "1 cup Pecorino Romano cheese, grated",
                "2 cloves garlic, minced",
                "Black pepper",
                "Salt for pasta water"
            ],
            "instructions": [
                "Cook spaghetti in salted boiling water until al dente.",
                "While pasta cooks, sauté pancetta until crispy.",
                "In a bowl, whisk egg yolks, cheese, and black pepper.",
                "Reserve 1 cup pasta water, then drain pasta.",
                "Add hot pasta to pancetta pan, remove from heat.",
                "Quickly mix in egg mixture, adding pasta water to create creamy sauce.",
                "Toss until pasta is coated (heat from pasta will cook eggs).",
                "Serve immediately with extra cheese and pepper."
            ],
            "servings": 6,
            "readyInMinutes": 25,
            "difficulty": "Medium",
            "calories": 480
        },
        "Greek Salad": {
            "ingredients": [
                "4 tomatoes, cut into wedges",
                "1 cucumber, sliced",
                "1 red onion, thinly sliced",
                "1 cup Kalamata olives",
                "8 oz feta cheese, cubed",
                "1/4 cup olive oil",
                "2 tbsp red wine vinegar",
                "1 tsp dried oregano",
                "Salt and pepper"
            ],
            "instructions": [
                "Combine tomatoes, cucumber, onion, and olives in a large bowl.",
                "Make dressing: whisk olive oil, vinegar, oregano, salt, and pepper.",
                "Pour dressing over vegetables and toss gently.",
                "Top with feta cheese cubes.",
                "Let sit for 5-10 minutes for flavors to meld.",
                "Serve at room temperature."
            ],
            "servings": 6,
            "readyInMinutes": 15,
            "difficulty": "Easy",
            "calories": 210
        },
        "Chicken Quesadilla": {
            "ingredients": [
                "2 cups cooked chicken, shredded",
                "4 large flour tortillas",
                "2 cups Mexican cheese blend, shredded",
                "1 bell pepper, diced",
                "1 onion, diced",
                "2 tbsp taco seasoning",
                "Sour cream, salsa, guacamole for serving"
            ],
            "instructions": [
                "Mix shredded chicken with taco seasoning.",
                "Sauté bell pepper and onion until soft.",
                "Heat a large skillet over medium heat.",
                "Place one tortilla in skillet, sprinkle cheese on half.",
                "Add chicken and vegetables, top with more cheese.",
                "Fold tortilla in half and cook until golden, about 2-3 minutes per side.",
                "Cut into triangles and serve with sour cream, salsa, and guacamole."
            ],
            "servings": 4,
            "readyInMinutes": 20,
            "difficulty": "Easy",
            "calories": 420
        },
        "Beef Tacos": {
            "ingredients": [
                "1 lb ground beef",
                "8 taco shells or tortillas",
                "1 packet taco seasoning",
                "Shredded lettuce",
                "Diced tomatoes",
                "Shredded cheese",
                "Sour cream",
                "Salsa",
                "Lime wedges"
            ],
            "instructions": [
                "Brown ground beef in a skillet over medium-high heat.",
                "Drain excess fat, add taco seasoning and water per package directions.",
                "Simmer for 5 minutes until sauce thickens.",
                "Warm taco shells according to package directions.",
                "Fill shells with seasoned beef.",
                "Top with lettuce, tomatoes, cheese, and sour cream.",
                "Serve with salsa and lime wedges."
            ],
            "servings": 4,
            "readyInMinutes": 20,
            "difficulty": "Easy",
            "calories": 380
        },
        "Pho Ga (Chicken Pho)": {
            "ingredients": [
                "1 whole chicken (3-4 lbs)",
                "2 inches ginger, sliced",
                "3 star anise",
                "2 cinnamon sticks",
                "1 onion, charred",
                "Rice noodles",
                "Bean sprouts, basil, lime, jalapeños for serving",
                "Fish sauce",
                "Salt"
            ],
            "instructions": [
                "Boil chicken in large pot with ginger, star anise, cinnamon, charred onion, and salt for 45 minutes.",
                "Remove chicken, shred meat, set aside.",
                "Strain broth, season with fish sauce to taste.",
                "Cook rice noodles according to package directions.",
                "Place noodles in bowls, top with shredded chicken.",
                "Pour hot broth over noodles and chicken.",
                "Serve with bean sprouts, basil, lime, and jalapeños."
            ],
            "servings": 6,
            "readyInMinutes": 60,
            "difficulty": "Medium",
            "calories": 320
        },
        "Grilled Cheese Sandwich": {
            "ingredients": [
                "2 slices bread (white, wheat, or sourdough)",
                "2 slices cheddar cheese (or American cheese)",
                "2 tbsp butter, softened",
                "Optional: 1 slice tomato or 2 slices cooked bacon"
            ],
            "instructions": [
                "Butter one side of each bread slice generously.",
                "Place one slice butter-side down in a skillet over medium heat.",
                "Add cheese slices on top of the bread in the pan.",
                "If using, add tomato or bacon on top of cheese.",
                "Place second bread slice on top, butter-side up.",
                "Cook for 2-3 minutes until bottom is golden brown.",
                "Flip sandwich carefully and cook another 2-3 minutes.",
                "Remove when both sides are golden and cheese is melted.",
                "Let cool for 1 minute, cut diagonally, and serve hot."
            ],
            "servings": 1,
            "readyInMinutes": 10,
            "difficulty": "Easy",
            "calories": 400
        },
        "Club Sandwich": {
            "ingredients": [
                "3 slices white or wheat bread, toasted",
                "4 oz sliced turkey breast",
                "4 slices cooked bacon",
                "2 slices cheddar or Swiss cheese",
                "2 lettuce leaves",
                "2 slices tomato",
                "2 tbsp mayonnaise",
                "Toothpicks for holding"
            ],
            "instructions": [
                "Toast bread slices until golden brown.",
                "Spread mayonnaise on one side of each toast slice.",
                "On first slice, layer turkey and cheese.",
                "Place second toast slice on top, mayo side down.",
                "On second slice, layer bacon, lettuce, and tomato.",
                "Top with third toast slice, mayo side down.",
                "Cut sandwich diagonally into quarters.",
                "Secure each quarter with a toothpick.",
                "Serve with chips or fries."
            ],
            "servings": 1,
            "readyInMinutes": 15,
            "difficulty": "Easy",
            "calories": 550
        },
        "BLT Sandwich": {
            "ingredients": [
                "2 slices bread, toasted",
                "4-6 slices bacon, cooked crispy",
                "2 lettuce leaves",
                "2-3 slices ripe tomato",
                "2 tbsp mayonnaise",
                "Salt and pepper to taste"
            ],
            "instructions": [
                "Cook bacon in skillet until crispy, drain on paper towels.",
                "Toast bread slices until golden brown.",
                "Spread mayonnaise on one side of each toast.",
                "On one slice, layer lettuce leaves.",
                "Add tomato slices, season with salt and pepper.",
                "Top with crispy bacon strips.",
                "Place second toast slice on top, mayo side down.",
                "Cut diagonally and serve immediately."
            ],
            "servings": 1,
            "readyInMinutes": 10,
            "difficulty": "Easy",
            "calories": 450
        },
        "Tomato Soup": {
            "ingredients": [
                "2 cans (28 oz each) crushed tomatoes",
                "1 onion, diced",
                "4 cloves garlic, minced",
                "2 cups vegetable broth",
                "1 cup heavy cream",
                "2 tbsp olive oil",
                "1 tsp sugar",
                "1 tsp dried basil",
                "Salt and pepper to taste"
            ],
            "instructions": [
                "Heat olive oil in large pot over medium heat.",
                "Sauté onion until soft, about 5 minutes.",
                "Add garlic and cook for 1 minute.",
                "Add crushed tomatoes, broth, sugar, and basil.",
                "Bring to boil, then reduce heat and simmer 20 minutes.",
                "Use immersion blender to purée until smooth.",
                "Stir in heavy cream and heat through.",
                "Season with salt and pepper to taste.",
                "Serve hot with grilled cheese sandwich or croutons."
            ],
            "servings": 6,
            "readyInMinutes": 35,
            "difficulty": "Easy",
            "calories": 220
        },
        "Chicken Noodle Soup": {
            "ingredients": [
                "1 lb boneless chicken breast",
                "8 cups chicken broth",
                "2 cups egg noodles",
                "3 carrots, sliced",
                "3 celery stalks, chopped",
                "1 onion, diced",
                "2 cloves garlic, minced",
                "2 tbsp olive oil",
                "1 bay leaf",
                "Fresh parsley for garnish",
                "Salt and pepper to taste"
            ],
            "instructions": [
                "Heat olive oil in large pot, sauté onion, carrots, and celery for 5 minutes.",
                "Add garlic and cook 1 minute more.",
                "Add chicken broth and bay leaf, bring to boil.",
                "Add chicken breast, reduce heat, and simmer 20 minutes.",
                "Remove chicken, shred with forks, and set aside.",
                "Add noodles to pot and cook according to package directions.",
                "Return shredded chicken to pot.",
                "Season with salt and pepper, remove bay leaf.",
                "Garnish with fresh parsley and serve hot."
            ],
            "servings": 6,
            "readyInMinutes": 40,
            "difficulty": "Easy",
            "calories": 250
        },
        "Pepperoni Pizza": {
            "ingredients": [
                "1 lb pizza dough",
                "1 cup pizza sauce or marinara",
                "2 cups shredded mozzarella cheese",
                "20-25 slices pepperoni",
                "2 tbsp olive oil",
                "1 tsp dried oregano",
                "Parmesan cheese for topping"
            ],
            "instructions": [
                "Preheat oven to 475°F (245°C).",
                "Roll out pizza dough on floured surface to 12-14 inch circle.",
                "Transfer to pizza pan or baking sheet.",
                "Spread pizza sauce evenly, leaving 1-inch border.",
                "Sprinkle mozzarella cheese over sauce.",
                "Arrange pepperoni slices evenly on top.",
                "Drizzle with olive oil and sprinkle oregano.",
                "Bake for 12-15 minutes until crust is golden and cheese bubbles.",
                "Sprinkle with Parmesan, slice, and serve hot."
            ],
            "servings": 4,
            "readyInMinutes": 25,
            "difficulty": "Easy",
            "calories": 320
        },
        "Mozzarella Sticks": {
            "ingredients": [
                "12 mozzarella string cheese sticks",
                "1 cup all-purpose flour",
                "2 eggs, beaten",
                "2 cups Italian breadcrumbs",
                "1 tsp garlic powder",
                "1 tsp Italian seasoning",
                "Vegetable oil for frying",
                "Marinara sauce for dipping"
            ],
            "instructions": [
                "Cut cheese sticks in half and freeze for 30 minutes.",
                "Set up breading station: flour in one bowl, beaten eggs in second, breadcrumbs mixed with garlic powder and Italian seasoning in third.",
                "Remove cheese from freezer.",
                "Coat each stick in flour, then egg, then breadcrumbs.",
                "Repeat egg and breadcrumb coating for double layer.",
                "Freeze breaded sticks for 30 minutes.",
                "Heat oil to 350°F in deep fryer or pot.",
                "Fry sticks in batches for 1-2 minutes until golden.",
                "Drain on paper towels and serve with marinara sauce."
            ],
            "servings": 6,
            "readyInMinutes": 20,
            "difficulty": "Medium",
            "calories": 280
        },
        "Onion Rings": {
            "ingredients": [
                "2 large onions, cut into 1/2-inch rings",
                "1 cup all-purpose flour",
                "1 cup buttermilk",
                "1 cup breadcrumbs or panko",
                "1 tsp paprika",
                "1 tsp garlic powder",
                "1/2 tsp cayenne pepper",
                "Vegetable oil for frying",
                "Salt to taste"
            ],
            "instructions": [
                "Separate onion slices into rings.",
                "Set up three bowls: flour in first, buttermilk in second, breadcrumbs mixed with paprika, garlic powder, and cayenne in third.",
                "Heat oil to 375°F in deep fryer or large pot.",
                "Dip onion rings in flour, then buttermilk, then breadcrumb mixture.",
                "Carefully place rings in hot oil, don't overcrowd.",
                "Fry for 2-3 minutes until golden brown.",
                "Remove with slotted spoon, drain on paper towels.",
                "Season with salt immediately.",
                "Serve hot with ranch or your favorite dipping sauce."
            ],
            "servings": 4,
            "readyInMinutes": 20,
            "difficulty": "Medium",
            "calories": 310
        },
        "Fish and Chips": {
            "ingredients": [
                "1.5 lbs cod or haddock fillets",
                "2 lbs russet potatoes, cut into thick fries",
                "1 cup all-purpose flour",
                "1 cup cold beer or sparkling water",
                "1 tsp baking powder",
                "Vegetable oil for frying",
                "Salt and malt vinegar",
                "Lemon wedges for serving"
            ],
            "instructions": [
                "Heat oil to 325°F and fry potato sticks for 4-5 minutes until soft but not brown. Drain and set aside.",
                "Increase oil temperature to 375°F.",
                "Make batter: whisk flour, baking powder, and beer until smooth.",
                "Pat fish dry and season with salt.",
                "Dip fish in batter, let excess drip off.",
                "Carefully lower fish into hot oil, fry 4-5 minutes until golden.",
                "Remove fish and drain on paper towels.",
                "Fry potatoes again at 375°F for 2-3 minutes until crispy and golden.",
                "Serve fish and chips with salt, malt vinegar, and lemon wedges."
            ],
            "servings": 4,
            "readyInMinutes": 45,
            "difficulty": "Medium",
            "calories": 650
        },
        "General Tso's Chicken": {
            "ingredients": [
                "1.5 lbs boneless chicken thighs, cut into chunks",
                "1/2 cup cornstarch",
                "2 eggs, beaten",
                "1/4 cup soy sauce",
                "3 tbsp rice vinegar",
                "3 tbsp sugar",
                "2 tbsp hoisin sauce",
                "1 tbsp sesame oil",
                "4 dried red chilies",
                "4 cloves garlic, minced",
                "1 tbsp fresh ginger, minced",
                "Vegetable oil for frying",
                "Green onions and sesame seeds for garnish"
            ],
            "instructions": [
                "Toss chicken pieces in cornstarch, then dip in beaten eggs.",
                "Heat oil to 350°F and fry chicken in batches until golden and crispy, about 4-5 minutes.",
                "Drain chicken on paper towels.",
                "In a bowl, mix soy sauce, rice vinegar, sugar, hoisin sauce, and sesame oil.",
                "Heat 2 tbsp oil in wok or large skillet over high heat.",
                "Add dried chilies, garlic, and ginger, stir-fry for 30 seconds.",
                "Add sauce mixture and bring to simmer.",
                "Add fried chicken and toss to coat in sauce.",
                "Garnish with green onions and sesame seeds, serve over rice."
            ],
            "servings": 4,
            "readyInMinutes": 35,
            "difficulty": "Medium",
            "calories": 520
        }
    }
    
    # Return specific recipe or fallback, then default
    return recipes.get(dish_name, fallback_recipes.get(dish_name, {
        "ingredients": [
            "Main protein or base ingredient",
            "Vegetables (onions, garlic, etc.)",
            "Seasonings and spices",
            "Cooking oil or butter",
            "Salt and pepper to taste"
        ],
        "instructions": [
            "Prepare all ingredients by washing, chopping, and measuring.",
            "Heat cooking oil in a pan over medium heat.",
            "Cook main ingredients according to recipe requirements.",
            "Add seasonings and adjust flavors to taste.",
            "Continue cooking until done, stirring occasionally.",
            "Serve hot and enjoy your meal!"
        ],
        "servings": 4,
        "readyInMinutes": 30,
        "difficulty": "Medium",
        "calories": 350
    }))

# Recipe endpoint (Spoonacular integration)
# OLD ENDPOINT REMOVED - Using new recipe endpoint below that returns proper structure

# Reverse geocode endpoint to get city name
@api_router.get("/geocode/reverse")
async def reverse_geocode(
    latitude: float,
    longitude: float,
    current_user: User = Depends(get_current_user)
):
    """Get city name from coordinates using Google Geocoding API"""
    try:
        if GOOGLE_PLACES_KEY:
            response = requests.get(
                "https://maps.googleapis.com/maps/api/geocode/json",
                params={
                    "latlng": f"{latitude},{longitude}",
                    "key": GOOGLE_PLACES_KEY
                },
                timeout=5
            )
            
            if response.status_code == 200:
                data = response.json()
                if data.get("results"):
                    # Extract city from address components
                    for result in data["results"]:
                        for component in result.get("address_components", []):
                            if "locality" in component.get("types", []):
                                return {"city": component.get("long_name", "your area")}
                    
                    # Fallback to first result's formatted address
                    return {"city": data["results"][0].get("formatted_address", "your area").split(",")[0]}
        
        return {"city": "your area"}
    except Exception as e:
        logger.warning(f"Reverse geocode error: {str(e)}")
        return {"city": "your area"}

# Restaurants endpoint (Yelp Fusion API integration)
@api_router.get("/yelp/quick-search")
async def yelp_quick_search(
    term: str,
    latitude: float,
    longitude: float,
    current_user: User = Depends(get_current_user)
):
    """Quick Yelp search for dish rating and distance overlay"""
    try:
        if not YELP_BEARER_TOKEN:
            return {"rating": None, "distance": None}
        
        headers = {"Authorization": f"Bearer {YELP_BEARER_TOKEN}"}
        params = {
            "term": term,
            "latitude": latitude,
            "longitude": longitude,
            "limit": 1,
            "sort_by": "best_match"
        }
        
        response = requests.get(
            "https://api.yelp.com/v3/businesses/search",
            headers=headers,
            params=params,
            timeout=3
        )
        
        if response.status_code == 200:
            data = response.json()
            businesses = data.get("businesses", [])
            
            if businesses and len(businesses) > 0:
                top_result = businesses[0]
                rating = top_result.get("rating", 0)
                distance_meters = top_result.get("distance", 0)
                distance_miles = round(distance_meters * 0.000621371 * 10) / 10
                
                return {
                    "rating": rating,
                    "distance": distance_miles
                }
        
        return {"rating": None, "distance": None}
        
    except Exception as e:
        logger.warning(f"Yelp quick search error: {str(e)}")
        return {"rating": None, "distance": None}

@api_router.get("/dishes/{dish_id}/restaurants")
async def get_restaurants(
    dish_id: str,
    latitude: float,
    longitude: float,
    user_timezone: Optional[str] = None,
    current_user: User = Depends(get_current_user)
):
    dish = await db.dishes.find_one({"id": dish_id})
    if not dish:
        raise HTTPException(status_code=404, detail="Dish not found")
    
    dish_name = dish["name"]
    
    # Check cache (60 minute TTL)
    cache_key = f"{dish_name}_{latitude}_{longitude}"
    current_time = time.time()
    
    if cache_key in yelp_cache:
        cached_time = yelp_cache_timestamps.get(cache_key, 0)
        if current_time - cached_time < 3600:  # 60 minutes
            logger.info(f"✅ Using cached Yelp results for {dish_name}")
            return yelp_cache[cache_key]
    
    # Use Yelp Fusion API
    try:
        # Call Yelp Fusion API
        headers = {
            "Authorization": f"Bearer {YELP_BEARER_TOKEN}"
        }
        
        params = {
            "term": dish_name,
            "latitude": latitude,
            "longitude": longitude,
            "radius": 8000,
            "categories": "restaurants",
            "limit": 12,
            "sort_by": "best_match"
        }
        
        response = requests.get(
            "https://api.yelp.com/v3/businesses/search",
            headers=headers,
            params=params,
            timeout=10
        )
        
        if response.status_code == 200:
            data = response.json()
            businesses = data.get("businesses", [])
            
            restaurants = []
            for business in businesses:
                # Fetch additional photos, website, and hours from business details
                business_photos = []
                business_website = None
                business_hours = None
                is_open_now = False
                
                try:
                    business_id = business.get("id")
                    details_response = requests.get(
                        f"https://api.yelp.com/v3/businesses/{business_id}",
                        headers={"Authorization": f"Bearer {YELP_BEARER_TOKEN}"},
                        timeout=2
                    )
                    if details_response.status_code == 200:
                        details = details_response.json()
                        business_photos = details.get("photos", [])[:3]  # Get up to 3 photos
                        business_website = details.get("url")  # Get website URL
                        business_hours = details.get("hours", [])  # Get hours (array of hour objects)
                        
                        # Check if restaurant is currently open
                        if business_hours and len(business_hours) > 0:
                            from datetime import datetime
                            import pytz
                            
                            # Use user's timezone if provided, otherwise detect from coordinates
                            if user_timezone:
                                try:
                                    tz = pytz.timezone(user_timezone)
                                except:
                                    # Fallback to UTC if invalid timezone
                                    tz = pytz.UTC
                            else:
                                # Fallback: detect from user's coordinates (passed as latitude/longitude params)
                                # Rough timezone mapping for US based on longitude
                                if longitude < -120:  # Pacific
                                    tz = pytz.timezone('America/Los_Angeles')
                                elif longitude < -105:  # Mountain  
                                    tz = pytz.timezone('America/Denver')
                                elif longitude < -90:  # Central
                                    tz = pytz.timezone('America/Chicago')
                                else:  # Eastern
                                    tz = pytz.timezone('America/New_York')
                            
                            # Get current time in USER'S local timezone
                            now = datetime.now(tz)
                            current_day = (now.weekday()) % 7  # 0 = Monday, 6 = Sunday (Yelp format)
                            current_time = int(now.strftime("%H%M"))  # e.g., 1430 for 2:30 PM
                            
                            # Check today's hours
                            hours_list = business_hours[0].get("open", [])
                            for period in hours_list:
                                if period.get("day") == current_day:
                                    start_time = int(period.get("start", "0000"))
                                    end_time = int(period.get("end", "2359"))
                                    
                                    # Log for debugging
                                    logger.debug(f"{business.get('name')}: Current={current_time}, Open={start_time}-{end_time}, Day={current_day}")
                                    
                                    # Handle overnight hours (e.g., 2200 to 0200)
                                    if period.get("is_overnight", False):
                                        # If overnight, check if current time is after start OR before end
                                        if current_time >= start_time or current_time <= end_time:
                                            is_open_now = True
                                            break
                                    else:
                                        # Normal hours
                                        if start_time <= current_time <= end_time:
                                            is_open_now = True
                                            break
                except Exception as e:
                    logger.warning(f"Error checking hours for {business.get('name')}: {str(e)}")
                    # If we can't determine hours and business is marked as closed, skip it
                    if business.get("is_closed", False):
                        is_open_now = False
                    else:
                        # If hours unavailable but business not marked closed, include it
                        is_open_now = True
                
                # Skip this restaurant if it's currently closed
                if not is_open_now:
                    logger.info(f"⏰ Skipping {business.get('name')} - currently closed")
                    continue
                # Convert distance to miles
                distance_meters = business.get("distance", 0)
                distance_miles = distance_meters * 0.000621371
                
                # Get photo URL - prefer business photos (more likely to show food)
                # If we got additional photos, use the first one (usually best/most representative)
                photo_url = business_photos[0] if business_photos else business.get("image_url", "")
                
                # Format price level
                price = business.get("price", "$")
                
                # Get coordinates
                coords = business.get("coordinates", {})
                bus_lat = coords.get("latitude")
                bus_lng = coords.get("longitude")
                
                # Extract city from location
                location = business.get("location", {})
                city = location.get("city", "")
                
                # Get restaurant name for URLs
                restaurant_name = business.get("name", "")
                
                # Check which delivery platforms are available
                # Use Yelp's transactions field from business details
                transactions = business.get("transactions", [])
                has_delivery = "delivery" in transactions
                has_pickup = "pickup" in transactions
                has_reservation = "restaurant_reservation" in transactions
                
                # Show all major delivery platforms for restaurants with delivery
                # This provides maximum options for users
                delivery_available = {
                    "has_delivery": has_delivery,
                    "has_pickup": has_pickup,
                    "doordash": has_delivery,
                    "ubereats": has_delivery,
                    "grubhub": has_delivery,
                    "postmates": has_delivery
                }
                
                # Build enhanced delivery links with restaurant name, city, and coordinates
                from urllib.parse import quote, quote_plus
                
                # URL-encode restaurant name and city for search
                encoded_name = quote_plus(restaurant_name)
                encoded_city = quote_plus(city)
                search_query = quote_plus(f"{restaurant_name} {city}")
                
                # DoorDash - Universal link format that works with app and web
                # Using store search format with coordinates
                doordash_link = f"https://www.doordash.com/search/store/{encoded_name}/?pickup_address={encoded_city}&affiliate=swipebite2025"
                
                # Uber Eats - Direct search with location
                # Format that pre-fills search bar
                ubereats_link = f"https://www.ubereats.com/search?q={search_query}&pl={bus_lat}%2C{bus_lng}"
                
                # Grubhub - Opens main page with location, user searches manually
                # Grubhub doesn't support URL-based search pre-fill in their app or web
                # This will open the app/web at their location and they can search from there
                grubhub_link = f"https://www.grubhub.com/?utm_source=swipebite&utm_medium=affiliate&utm_campaign={quote_plus(restaurant_name)}"
                
                # Postmates - Search with location
                postmates_link = f"https://postmates.com/search/{search_query}"
                
                restaurant = {
                    "id": business.get("id"),
                    "name": restaurant_name,
                    "address": ", ".join(location.get("display_address", [])),
                    "distance": int(distance_meters),
                    "distance_miles": round(distance_miles, 2),
                    "rating": business.get("rating", 0),
                    "review_count": business.get("review_count", 0),
                    "price": price,
                    "photo_url": photo_url,
                    "photos": business_photos if business_photos else [photo_url],  # All photos for gallery
                    "categories": [cat.get("title") for cat in business.get("categories", [])],
                    "latitude": bus_lat,
                    "longitude": bus_lng,
                    "phone": business.get("phone", ""),
                    "website": business_website,  # Restaurant's website from business details
                    "hours": business_hours[0].get("open", []) if business_hours and len(business_hours) > 0 else [],  # Operating hours
                    "yelp_url": business.get("url", ""),
                    "is_closed": business.get("is_closed", False),
                    "delivery_available": delivery_available,  # Dict with platform availability
                    "links": {
                        "yelp": business.get("url", ""),
                        "google_maps": f"https://www.google.com/maps/search/?api=1&query={quote(restaurant_name)}",
                        "doordash": doordash_link,
                        "ubereats": ubereats_link,
                        "grubhub": grubhub_link,
                        "postmates": postmates_link
                    }
                }
                restaurants.append(restaurant)
            
            if restaurants:
                logger.info(f"✅ Found {len(restaurants)} restaurants via Yelp Fusion API for {dish_name}")
                result = {
                    "restaurants": restaurants,
                    "count": len(restaurants),
                    "source": "yelp",
                    "powered_by": "Yelp"
                }
                
                # Cache the result
                yelp_cache[cache_key] = result
                yelp_cache_timestamps[cache_key] = current_time
                
                return result
        
        elif response.status_code == 401:
            logger.error("❌ Yelp API: Invalid Bearer token (401)")
        elif response.status_code == 429:
            logger.warning("⚠️ Yelp API: Rate limit exceeded (429)")
        else:
            logger.warning(f"⚠️ Yelp API error: {response.status_code}")
    except Exception as e:
        logger.warning(f"Google Places API error: {str(e)}, using fallback data")
    
    # No restaurants found via Yelp API
    logger.info(f"No restaurants found for {dish['name']} near provided location")
    return {"restaurants": [], "count": 0}


@api_router.get("/dishes/{dish_id}/enhanced-image")
async def get_dish_enhanced_image(
    dish_id: str,
    latitude: Optional[float] = None,
    longitude: Optional[float] = None,
    current_user: User = Depends(get_current_user)
):
    """
    Get enhanced dish image with NEW strict priority:
    1. Spoonacular #1 result (professional, exact dish - 95% hit rate!)
    2. Yelp top restaurant photo (real local plate)
    3. Foodish (last-resort fallback only)
    
    NEVER uses Unsplash. Results cached for 48 hours.
    """
    dish = await db.dishes.find_one({"id": dish_id})
    if not dish:
        raise HTTPException(status_code=404, detail="Dish not found")
    
    dish_name = dish.get("name", "")
    fallback_url = dish.get("image_url", "")
    
    # Fetch enhanced image with parallel API calls
    result = await get_enhanced_dish_image(
        dish_name=dish_name,
        fallback_url=fallback_url,
        latitude=latitude,
        longitude=longitude
    )
    
    return result


# Favorites endpoints
@api_router.post("/favorites")
async def add_favorite(favorite_data: FavoriteCreate, current_user: User = Depends(get_current_user)):
    # Check if already favorited
    existing = await db.favorites.find_one({
        "user_id": current_user.id,
        "dish_id": favorite_data.dish_id
    })
    
    if existing:
        # Update action
        await db.favorites.update_one(
            {"id": existing["id"]},
            {"$set": {"action": favorite_data.action}}
        )
        return {"message": "Favorite updated"}
    
    favorite = Favorite(
        user_id=current_user.id,
        dish_id=favorite_data.dish_id,
        action=favorite_data.action
    )
    await db.favorites.insert_one(favorite.dict())
    return {"message": "Favorite added"}

@api_router.get("/favorites")
async def get_favorites(current_user: User = Depends(get_current_user)):
    favorites = await db.favorites.find({"user_id": current_user.id}).to_list(100)
    
    # Get dish details for each favorite
    result = []
    for fav in favorites:
        dish = await db.dishes.find_one({"id": fav["dish_id"]})
        if dish:
            result.append({
                "favorite_id": fav["id"],
                "action": fav["action"],
                "created_at": fav["created_at"],
                "dish": Dish(**dish).dict()
            })
    
    return result

@api_router.delete("/favorites/{favorite_id}")
async def delete_favorite(favorite_id: str, current_user: User = Depends(get_current_user)):
    result = await db.favorites.delete_one({
        "id": favorite_id,
        "user_id": current_user.id
    })
    
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Favorite not found")
    
    return {"message": "Favorite deleted"}

# Replace all dishes with new dataset
@api_router.post("/admin/replace-dishes")
async def replace_dishes():
    # Clear existing dishes
    await db.dishes.delete_many({})
    
    # Load new 150 realistic dishes
    new_dishes = generate_150_realistic_dishes()
    await db.dishes.insert_many(new_dishes)
    
    return {"message": "Dishes replaced successfully", "count": len(new_dishes)}

def generate_150_realistic_dishes():
    """Generate 70 curated dishes - top 10 USA favorites per cuisine (7 cuisines) with verified high-quality photos"""
    
    dishes_data = [
        # Japanese (top 10 in USA)
        {"name": "Sushi Roll", "description": "Fresh fish and rice wrapped in seaweed", "cuisine": "Japanese", "meal_type": "dinner", "tags": ["healthy"], "image": "https://images.unsplash.com/photo-1579584425555-c3ce17fd4351?w=800&q=80"},
        {"name": "California Roll", "description": "Crab, avocado, and cucumber sushi roll", "cuisine": "Japanese", "meal_type": "dinner", "tags": ["popular"], "image": "https://images.unsplash.com/photo-1617196034796-73dfa7b1fd56?w=800&q=80"},
        {"name": "Spicy Tuna Roll", "description": "Tuna with spicy mayo wrapped in rice and seaweed", "cuisine": "Japanese", "meal_type": "dinner", "tags": ["spicy"], "image": "https://images.unsplash.com/photo-1564489563601-c53cfc451e93?w=800&q=80"},
        {"name": "Ramen", "description": "Rich noodle soup with pork and soft-boiled egg", "cuisine": "Japanese", "meal_type": "dinner", "tags": ["comfort-food"], "image": "https://images.unsplash.com/photo-1623341214825-9f4f963727da?w=800&q=80"},
        {"name": "Chicken Teriyaki", "description": "Grilled chicken glazed with teriyaki sauce", "cuisine": "Japanese", "meal_type": "dinner", "tags": ["sweet"], "image": "https://images.unsplash.com/photo-1606755456206-b0d2e6b2c5e8?w=800&q=80"},
        {"name": "Gyoza", "description": "Pan-fried Japanese dumplings", "cuisine": "Japanese", "meal_type": "snack", "tags": ["crispy"], "image": "https://images.unsplash.com/photo-1626082908445-0bb5db3e6905?w=800&q=80"},
        {"name": "Edamame", "description": "Steamed soybeans with sea salt", "cuisine": "Japanese", "meal_type": "snack", "tags": ["healthy"], "image": "https://images.unsplash.com/photo-1568096889942-6eedde686635?w=800&q=80"},
        {"name": "Chicken Katsu", "description": "Breaded fried chicken cutlet", "cuisine": "Japanese", "meal_type": "dinner", "tags": ["crispy"], "image": "https://images.unsplash.com/photo-1604329759208-85bd65665f22?w=800&q=80"},
        {"name": "Tempura Shrimp", "description": "Lightly battered fried shrimp", "cuisine": "Japanese", "meal_type": "dinner", "tags": ["crispy"], "image": "https://images.unsplash.com/photo-1580959375944-620a1a279a8e?w=800&q=80"},
        {"name": "Miso Soup", "description": "Traditional soup with tofu and seaweed", "cuisine": "Japanese", "meal_type": "snack", "tags": ["healthy"], "image": "https://images.unsplash.com/photo-1606403503783-5f8d2f6d2b1e?w=800&q=80"},

        # Indian (top 10 in USA)
        {"name": "Butter Chicken", "description": "Tender chicken in rich tomato cream sauce", "cuisine": "Indian", "meal_type": "dinner", "tags": ["creamy"], "image": "https://images.unsplash.com/photo-1603894584373-5ac82b2ae398?w=800&q=80"},
        {"name": "Chicken Tikka Masala", "description": "Grilled chicken in spiced curry sauce", "cuisine": "Indian", "meal_type": "dinner", "tags": ["spicy"], "image": "https://images.unsplash.com/photo-1565557623262-b51c2513a641?w=800&q=80"},
        {"name": "Garlic Naan", "description": "Tandoor-baked flatbread with garlic", "cuisine": "Indian", "meal_type": "snack", "tags": ["vegetarian"], "image": "https://images.unsplash.com/photo-1601050690597-df0568f70950?w=800&q=80"},
        {"name": "Chicken Biryani", "description": "Fragrant basmati rice with spiced chicken", "cuisine": "Indian", "meal_type": "dinner", "tags": ["aromatic"], "image": "https://images.unsplash.com/photo-1563379091339-03b21ab4a4f8?w=800&q=80"},
        {"name": "Samosa", "description": "Crispy fried pastry with spiced potatoes", "cuisine": "Indian", "meal_type": "snack", "tags": ["vegetarian"], "image": "https://images.unsplash.com/photo-1601050690597-df0568f70950?w=800&q=80"},
        {"name": "Palak Paneer", "description": "Spinach curry with Indian cottage cheese", "cuisine": "Indian", "meal_type": "dinner", "tags": ["vegetarian"], "image": "https://images.unsplash.com/photo-1645696329251-1d3b4e2b9c3a?w=800&q=80"},
        {"name": "Chana Masala", "description": "Spiced chickpea curry", "cuisine": "Indian", "meal_type": "dinner", "tags": ["vegetarian"], "image": "https://images.unsplash.com/photo-1585937421612-70a008356fbe?w=800&q=80"},
        {"name": "Malai Kofta", "description": "Vegetable dumplings in creamy curry", "cuisine": "Indian", "meal_type": "dinner", "tags": ["vegetarian"], "image": "https://images.unsplash.com/photo-1631452180519-c014fe946bc7?w=800&q=80"},
        {"name": "Dal Tadka", "description": "Yellow lentils with spiced tempering", "cuisine": "Indian", "meal_type": "dinner", "tags": ["vegetarian"], "image": "https://images.unsplash.com/photo-1546833999-b9f581a1996d?w=800&q=80"},
        {"name": "Vegetable Korma", "description": "Mixed vegetables in mild creamy curry", "cuisine": "Indian", "meal_type": "dinner", "tags": ["vegetarian"], "image": "https://images.unsplash.com/photo-1585937421612-70a008356fbe?w=800&q=80"},

        # Mexican (top 10 in USA)
        {"name": "Tacos", "description": "Seasoned meat in soft or crispy tortillas", "cuisine": "Mexican", "meal_type": "dinner", "tags": ["classic"], "image": "https://images.unsplash.com/photo-1565299585323-38d6b0865b47?w=800&q=80"},
        {"name": "Quesadilla", "description": "Grilled tortilla with melted cheese", "cuisine": "Mexican", "meal_type": "lunch", "tags": ["quick"], "image": "https://images.unsplash.com/photo-1618040996337-56904b7850b9?w=800&q=80"},
        {"name": "Guacamole & Chips", "description": "Fresh avocado dip with crispy tortilla chips", "cuisine": "Mexican", "meal_type": "snack", "tags": ["vegetarian"], "image": "https://images.unsplash.com/photo-1541592106381-b31e9678c0ce?w=800&q=80"},
        {"name": "Chicken Burrito", "description": "Large flour tortilla stuffed with chicken and beans", "cuisine": "Mexican", "meal_type": "lunch", "tags": ["filling"], "image": "https://images.unsplash.com/photo-1626700051175-6818013e1d4f?w=800&q=80"},
        {"name": "Carne Asada", "description": "Grilled marinated beef steak", "cuisine": "Mexican", "meal_type": "dinner", "tags": ["grilled"], "image": "https://images.unsplash.com/photo-1615870216519-2f9fa575fa5c?w=800&q=80"},
        {"name": "Nachos", "description": "Tortilla chips with cheese, meat, and toppings", "cuisine": "Mexican", "meal_type": "snack", "tags": ["shareable"], "image": "https://images.unsplash.com/photo-1582169296194-e4d644c48063?w=800&q=80"},
        {"name": "Enchiladas", "description": "Rolled tortillas with sauce and melted cheese", "cuisine": "Mexican", "meal_type": "dinner", "tags": ["comfort-food"], "image": "https://images.unsplash.com/photo-1599974981275-2a3946e48cb5?w=800&q=80"},
        {"name": "Churros", "description": "Fried dough pastry dusted with cinnamon sugar", "cuisine": "Mexican", "meal_type": "dessert", "tags": ["sweet"], "image": "https://images.unsplash.com/photo-1626082927389-5f9c6e0e0871?w=800&q=80"},
        {"name": "Fajitas", "description": "Sizzling grilled meat with peppers and onions", "cuisine": "Mexican", "meal_type": "dinner", "tags": ["interactive"], "image": "https://images.unsplash.com/photo-1619221882018-1c878e50b6df?w=800&q=80"},
        {"name": "Elote", "description": "Mexican street corn with mayo and chili", "cuisine": "Mexican", "meal_type": "snack", "tags": ["street-food"], "image": "https://images.unsplash.com/photo-1593759608825-37f29e5c8a25?w=800&q=80"},

        # American (top 10 in USA)
        {"name": "Cheeseburger", "description": "Juicy beef patty with melted cheese", "cuisine": "American", "meal_type": "lunch", "tags": ["classic"], "image": "https://images.unsplash.com/photo-1568901346375-23c9450c58cd?w=800&q=80"},
        {"name": "Pepperoni Pizza", "description": "Classic pizza with pepperoni and mozzarella", "cuisine": "American", "meal_type": "dinner", "tags": ["classic"], "image": "https://images.unsplash.com/photo-1628840042765-356cda07504e?w=800&q=80"},
        {"name": "Buffalo Wings", "description": "Spicy chicken wings with blue cheese dip", "cuisine": "American", "meal_type": "snack", "tags": ["spicy"], "image": "https://images.unsplash.com/photo-1608039829572-78524f79c4c7?w=800&q=80"},
        {"name": "Mac & Cheese", "description": "Creamy macaroni in rich cheese sauce", "cuisine": "American", "meal_type": "lunch", "tags": ["comfort-food"], "image": "https://images.unsplash.com/photo-1486876460957-00fdd6ceaf5d?w=800&q=80"},
        {"name": "Fried Chicken", "description": "Crispy Southern-style fried chicken", "cuisine": "American", "meal_type": "dinner", "tags": ["comfort-food"], "image": "https://images.unsplash.com/photo-1626645738196-c2a7c87a8f58?w=800&q=80"},
        {"name": "Hot Dog", "description": "Grilled sausage in a bun with condiments", "cuisine": "American", "meal_type": "lunch", "tags": ["quick"], "image": "https://images.unsplash.com/photo-1612392061787-2d078b3e573c?w=800&q=80"},
        {"name": "BBQ Ribs", "description": "Slow-cooked pork ribs with BBQ sauce", "cuisine": "American", "meal_type": "dinner", "tags": ["smoky"], "image": "https://images.unsplash.com/photo-1544025162-d76694265947?w=800&q=80"},
        {"name": "Pancakes", "description": "Fluffy breakfast pancakes with maple syrup", "cuisine": "American", "meal_type": "breakfast", "tags": ["sweet"], "image": "https://images.unsplash.com/photo-1506084868230-bb9d95c24759?w=800&q=80"},
        {"name": "Apple Pie", "description": "Classic American dessert with cinnamon apples", "cuisine": "American", "meal_type": "dessert", "tags": ["sweet"], "image": "https://images.unsplash.com/photo-1535920527002-b35e96722eb9?w=800&q=80"},
        {"name": "Grilled Cheese", "description": "Melted cheese between toasted bread", "cuisine": "American", "meal_type": "lunch", "tags": ["comfort-food"], "image": "https://images.unsplash.com/photo-1528736235302-52922df5c122?w=800&q=80"},

        # Thai (top 10 in USA)
        {"name": "Pad Thai", "description": "Stir-fried rice noodles with shrimp and peanuts", "cuisine": "Thai", "meal_type": "dinner", "tags": ["classic"], "image": "https://images.unsplash.com/photo-1559314809-0d155014e29e?w=800&q=80"},
        {"name": "Green Curry", "description": "Spicy coconut curry with Thai basil", "cuisine": "Thai", "meal_type": "dinner", "tags": ["spicy"], "image": "https://images.unsplash.com/photo-1455619452474-d2be8b1e70cd?w=800&q=80"},
        {"name": "Tom Yum Soup", "description": "Hot and sour soup with shrimp and lemongrass", "cuisine": "Thai", "meal_type": "lunch", "tags": ["spicy"], "image": "https://images.unsplash.com/photo-1562565652-a0d8f0c59eb4?w=800&q=80"},
        {"name": "Drunken Noodles", "description": "Spicy stir-fried wide rice noodles with basil", "cuisine": "Thai", "meal_type": "dinner", "tags": ["spicy"], "image": "https://images.unsplash.com/photo-1626804475297-41608ea09aeb?w=800&q=80"},
        {"name": "Mango Sticky Rice", "description": "Sweet sticky rice with fresh mango", "cuisine": "Thai", "meal_type": "dessert", "tags": ["sweet"], "image": "https://images.unsplash.com/photo-1604536640346-cc56c31b7ad3?w=800&q=80"},
        {"name": "Spring Rolls", "description": "Fresh rice paper rolls with vegetables and shrimp", "cuisine": "Thai", "meal_type": "snack", "tags": ["healthy"], "image": "https://images.unsplash.com/photo-1606493302146-31a25c49f81c?w=800&q=80"},
        {"name": "Red Curry", "description": "Rich coconut curry with red chili paste", "cuisine": "Thai", "meal_type": "dinner", "tags": ["spicy"], "image": "https://images.unsplash.com/photo-1631515242808-497c82075e45?w=800&q=80"},
        {"name": "Pineapple Fried Rice", "description": "Fried rice served in a pineapple half", "cuisine": "Thai", "meal_type": "dinner", "tags": ["sweet"], "image": "https://images.unsplash.com/photo-1604329760661-e71dc83f8f26?w=800&q=80"},
        {"name": "Thai Iced Tea", "description": "Sweet and creamy iced tea", "cuisine": "Thai", "meal_type": "snack", "tags": ["sweet"], "image": "https://images.unsplash.com/photo-1556679343-c7306c1976bc?w=800&q=80"},
        {"name": "Chicken Satay", "description": "Grilled chicken skewers with peanut sauce", "cuisine": "Thai", "meal_type": "snack", "tags": ["grilled"], "image": "https://images.unsplash.com/photo-1529563021893-cc83c992d75d?w=800&q=80"},

        # Italian (top 10 in USA)
        {"name": "Spaghetti Carbonara", "description": "Creamy pasta with bacon and Parmesan", "cuisine": "Italian", "meal_type": "dinner", "tags": ["comfort-food"], "image": "https://images.unsplash.com/photo-1621996346565-e3dbc44ae37b?w=800&q=80"},
        {"name": "Margherita Pizza", "description": "Classic pizza with tomato, mozzarella, and basil", "cuisine": "Italian", "meal_type": "dinner", "tags": ["classic"], "image": "https://images.unsplash.com/photo-1604068549290-dea0e4a305ca?w=800&q=80"},
        {"name": "Fettuccine Alfredo", "description": "Creamy pasta with Parmesan sauce", "cuisine": "Italian", "meal_type": "dinner", "tags": ["creamy"], "image": "https://images.unsplash.com/photo-1645112411341-6c4fd023714a?w=800&q=80"},
        {"name": "Lasagna", "description": "Layered pasta with meat sauce and cheese", "cuisine": "Italian", "meal_type": "dinner", "tags": ["comfort-food"], "image": "https://images.unsplash.com/photo-1574894709920-11d0f0d2e7b7?w=800&q=80"},
        {"name": "Chicken Parmesan", "description": "Breaded chicken with marinara and melted cheese", "cuisine": "Italian", "meal_type": "dinner", "tags": ["comfort-food"], "image": "https://images.unsplash.com/photo-1632778149955-e80f8ceca2e8?w=800&q=80"},
        {"name": "Tiramisu", "description": "Coffee-soaked dessert with mascarpone cream", "cuisine": "Italian", "meal_type": "dessert", "tags": ["sweet"], "image": "https://images.unsplash.com/photo-1571877227200-a6dd153fd7fa?w=800&q=80"},
        {"name": "Meatball Sub", "description": "Italian meatballs in marinara on a sub roll", "cuisine": "Italian", "meal_type": "lunch", "tags": ["comfort-food"], "image": "https://images.unsplash.com/photo-1621996346565-e3dbc44ae37b?w=800&q=80"},
        {"name": "Caesar Salad", "description": "Romaine lettuce with Caesar dressing and croutons", "cuisine": "Italian", "meal_type": "lunch", "tags": ["healthy"], "image": "https://images.unsplash.com/photo-1546793665-c74683f339c1?w=800&q=80"},
        {"name": "Garlic Bread", "description": "Toasted bread with garlic butter", "cuisine": "Italian", "meal_type": "snack", "tags": ["vegetarian"], "image": "https://images.unsplash.com/photo-1573140401552-3fab0b24306f?w=800&q=80"},
        {"name": "Cannoli", "description": "Crispy pastry tubes filled with sweet ricotta", "cuisine": "Italian", "meal_type": "dessert", "tags": ["sweet"], "image": "https://images.unsplash.com/photo-1516100882582-96c3a05fe590?w=800&q=80"},

        # Chinese (top 10 in USA)
        {"name": "Orange Chicken", "description": "Crispy chicken in sweet orange sauce", "cuisine": "Chinese", "meal_type": "dinner", "tags": ["sweet"], "image": "https://images.unsplash.com/photo-1563245372-1b24b65e38ed?w=800&q=80"},
        {"name": "General Tso's Chicken", "description": "Spicy-sweet fried chicken with chilies", "cuisine": "Chinese", "meal_type": "dinner", "tags": ["spicy"], "image": "https://images.unsplash.com/photo-1525755662778-989d0524087e?w=800&q=80"},
        {"name": "Chicken Fried Rice", "description": "Wok-fried rice with chicken and vegetables", "cuisine": "Chinese", "meal_type": "lunch", "tags": ["quick"], "image": "https://images.unsplash.com/photo-1603133872878-684f208fb84b?w=800&q=80"},
        {"name": "Lo Mein", "description": "Stir-fried soft noodles with vegetables", "cuisine": "Chinese", "meal_type": "lunch", "tags": ["quick"], "image": "https://images.unsplash.com/photo-1585032226651-759b368d7246?w=800&q=80"},
        {"name": "Sweet & Sour Chicken", "description": "Crispy chicken in tangy sweet sauce", "cuisine": "Chinese", "meal_type": "dinner", "tags": ["sweet"], "image": "https://images.unsplash.com/photo-1635956881951-a2d7ac4c76ba?w=800&q=80"},
        {"name": "Dumplings", "description": "Steamed or fried pork dumplings", "cuisine": "Chinese", "meal_type": "snack", "tags": ["authentic"], "image": "https://images.unsplash.com/photo-1563245372-1b24b65e38ed?w=800&q=80"},
        {"name": "Egg Rolls", "description": "Crispy fried rolls with vegetable filling", "cuisine": "Chinese", "meal_type": "snack", "tags": ["crispy"], "image": "https://images.unsplash.com/photo-1620069022146-8a0c7c1506c6?w=800&q=80"},
        {"name": "Beef & Broccoli", "description": "Tender beef with broccoli in brown sauce", "cuisine": "Chinese", "meal_type": "dinner", "tags": ["healthy"], "image": "https://images.unsplash.com/photo-1603133872878-684f928eabe1?w=800&q=80"},
        {"name": "Kung Pao Chicken", "description": "Spicy stir-fry with peanuts and chilies", "cuisine": "Chinese", "meal_type": "dinner", "tags": ["spicy"], "image": "https://images.unsplash.com/photo-1603133872878-684f928eabe1?w=800&q=80"},
        {"name": "Crab Rangoon", "description": "Fried wontons with cream cheese and crab", "cuisine": "Chinese", "meal_type": "snack", "tags": ["crispy"], "image": "https://images.unsplash.com/photo-1626082927389-6364b68d87f4?w=800&q=80"},
    ]
    
    # Convert to proper format with image URLs and price ranges
    formatted_dishes = []
    for i, dish in enumerate(dishes_data):
        # Assign price ranges based on cuisine and dish type
        price_range = "$$"
        if dish["cuisine"] in ["Japanese", "Mediterranean"] or "premium" in dish.get("tags", []):
            price_range = "$$$"
        elif dish["meal_type"] in ["snack", "breakfast"]:
            price_range = "$"
        
        dish_object = {
            "id": str(i + 1),
            "name": dish["name"],
            "description": dish["description"],
            "image_url": dish.get("image", "https://images.unsplash.com/photo-1565299624946-b28f40a0ae38"),
            "cuisine": dish["cuisine"],
            "meal_type": dish["meal_type"],
            "tags": dish["tags"],
            "dietary_info": extract_dietary_info(dish["tags"]),
            "allergens": extract_allergens(dish["name"], dish["description"], dish["tags"]),
            "price_range": price_range,
            "recipe_url": f"https://example.com/recipes/{dish['name'].lower().replace(' ', '-')}",
            "grocery_url": f"https://example.com/grocery/{dish['name'].lower().replace(' ', '-')}",
            "restaurant_url": f"https://example.com/restaurants/{dish['name'].lower().replace(' ', '-')}"
        }
        
        # Add spoonacular_id if it exists
        if "spoonacular_id" in dish:
            dish_object["spoonacular_id"] = dish["spoonacular_id"]
        
        formatted_dishes.append(dish_object)
    
    return formatted_dishes

def extract_dietary_info(tags):
    """Extract dietary information from tags"""
    dietary = []
    if "vegetarian" in tags:
        dietary.append("vegetarian")
    if "vegan" in tags:
        dietary.append("vegan")
    if "gluten-free" in tags:
        dietary.append("gluten-free")
    return dietary


def extract_allergens(name, description, tags):
    """Extract allergens from dish name, description, and tags"""
    allergens = []
    name_lower = name.lower()
    desc_lower = description.lower()
    combined = f"{name_lower} {desc_lower}"
    
    # Dairy allergens
    dairy_keywords = ['cheese', 'cream', 'butter', 'milk', 'dairy', 'mozzarella', 'parmesan', 'cheddar', 'alfredo', 'carbonara', 'ricotta', 'yogurt', 'paneer']
    if any(keyword in combined for keyword in dairy_keywords):
        allergens.append('dairy')
    
    # Egg allergens  
    egg_keywords = ['egg', 'eggs', 'carbonara', 'benedict', 'omelette', 'omelet', 'frittata', 'quiche', 'french toast', 'custard', 'mayonnaise', 'mayo']
    if any(keyword in combined for keyword in egg_keywords):
        allergens.append('eggs')
    
    # Nut allergens
    nut_keywords = ['nut', 'nuts', 'peanut', 'almond', 'cashew', 'walnut', 'pecan', 'pistachio', 'hazelnut', 'macadamia', 'pesto']
    if any(keyword in combined for keyword in nut_keywords):
        allergens.append('nuts')
    
    # Shellfish allergens
    shellfish_keywords = ['shrimp', 'prawn', 'crab', 'lobster', 'crayfish', 'clam', 'mussel', 'oyster', 'scallop', 'shellfish', 'seafood']
    if any(keyword in combined for keyword in shellfish_keywords):
        allergens.append('shellfish')
    
    # Gluten allergens
    gluten_keywords = ['bread', 'pasta', 'noodle', 'wheat', 'flour', 'breaded', 'battered', 'pizza', 'tortilla', 'wrap', 'bun', 'roll', 'sandwich']
    if any(keyword in combined for keyword in gluten_keywords) and 'gluten-free' not in tags:
        allergens.append('gluten')
    
    # Soy allergens
    soy_keywords = ['soy', 'tofu', 'edamame', 'teriyaki', 'miso']
    if any(keyword in combined for keyword in soy_keywords):
        allergens.append('soy')
    
    return allergens


def get_all_dishes():
    """Return the curated list of dishes with IDs"""
    return generate_150_realistic_dishes()


async def seed_dishes():
    """Seed the database with initial dishes if empty"""
    count = await db.dishes.count_documents({})
    
    if count == 0:
        logger.info("🌱 Seeding database with popular dishes...")
        dishes = get_all_dishes()
        if dishes:
            await db.dishes.insert_many(dishes)
            logger.info(f"✅ Seeded {len(dishes)} popular dishes")
    else:
        logger.info(f"📊 Database already has {count} dishes")


@app.on_event("startup")
async def startup_event():
    await seed_dishes()


# Authentication endpoints
@api_router.post("/auth/register", response_model=TokenResponse)
async def register(user_data: UserRegister):
    # Check if user already exists
    existing_user = await db.users.find_one({"email": user_data.email})
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    # Hash password
    hashed_password = pwd_context.hash(user_data.password)
    
    # Create new user
    user = {
        "id": str(uuid.uuid4()),
        "email": user_data.email,
        "name": user_data.name,
        "password": hashed_password,
        "created_at": datetime.utcnow()
    }
    
    await db.users.insert_one(user)
    
    # Create token
    access_token = create_access_token(data={"sub": user["email"]})
    
    return {"access_token": access_token, "token_type": "bearer"}


@api_router.post("/auth/login", response_model=TokenResponse)
async def login(credentials: UserLogin):
    user = await db.users.find_one({"email": credentials.email})
    
    if not user or not pwd_context.verify(credentials.password, user["password"]):
        raise HTTPException(
            status_code=401,
            detail="Incorrect email or password"
        )
    
    access_token = create_access_token(data={"sub": user["email"]})
    
    return {"access_token": access_token, "token_type": "bearer"}


@api_router.get("/auth/me", response_model=User)
async def get_current_user_endpoint(current_user: User = Depends(get_current_user)):
    return current_user


# Dishes endpoints
@api_router.get("/dishes", response_model=List[Dish])
async def get_dishes(
    exclude_dairy: Optional[bool] = False,
    exclude_eggs: Optional[bool] = False,
    exclude_nuts: Optional[bool] = False,
    exclude_shellfish: Optional[bool] = False,
    exclude_gluten: Optional[bool] = False,
    exclude_soy: Optional[bool] = False,
    cuisine: Optional[str] = None,
    meal_type: Optional[str] = None,
    tags: Optional[str] = None,
    latitude: Optional[float] = None,
    longitude: Optional[float] = None,
    max_distance: Optional[float] = None,  # in miles
    current_user: User = Depends(get_current_user)
):
    """
    Get all dishes with optional filtering by allergens, cuisine, meal type, tags, and location.
    Location filtering will find closest restaurants and only return dishes available nearby.
    """
    query = {}
    
    # Build allergen exclusion query
    allergen_exclusions = []
    if exclude_dairy:
        allergen_exclusions.append({"allergens": {"$ne": "dairy"}})
    if exclude_eggs:
        allergen_exclusions.append({"allergens": {"$ne": "eggs"}})
    if exclude_nuts:
        allergen_exclusions.append({"allergens": {"$ne": "nuts"}})
    if exclude_shellfish:
        allergen_exclusions.append({"allergens": {"$ne": "shellfish"}})
    if exclude_gluten:
        allergen_exclusions.append({"allergens": {"$ne": "gluten"}})
    if exclude_soy:
        allergen_exclusions.append({"allergens": {"$ne": "soy"}})
    
    if allergen_exclusions:
        query["$and"] = allergen_exclusions
    
    # Add other filters
    if cuisine:
        query["cuisine"] = cuisine
    if meal_type:
        query["meal_type"] = meal_type
    if tags:
        query["tags"] = {"$in": tags.split(",")}
    
    logger.info(f"📊 Fetching dishes with query: {query}")
    logger.info(f"📊 Filter params - excludeDairy:{exclude_dairy}, excludeEggs:{exclude_eggs}, lat:{latitude}, maxDist:{max_distance}")
    
    dishes = await db.dishes.find(query).to_list(1000)
    logger.info(f"📊 Fetched {len(dishes)} dishes from database. Query: {query}")
    
    # Location-based filtering if coordinates provided
    if latitude and longitude and max_distance:
        filtered_dishes = []
        max_distance_km = max_distance * 1.60934  # Convert miles to km
        
        # For each dish, check if there are nearby restaurants
        async with httpx.AsyncClient(timeout=5.0) as client:
            tasks = []
            for dish in dishes:
                task = check_dish_availability(client, dish, latitude, longitude, max_distance_km)
                tasks.append(task)
            
            results = await asyncio.gather(*tasks, return_exceptions=True)
            
            for dish, is_available in zip(dishes, results):
                if isinstance(is_available, bool) and is_available:
                    filtered_dishes.append(dish)
        
        logger.info(f"📍 Location filter: {len(filtered_dishes)}/{len(dishes)} dishes available within {max_distance} miles")
        dishes = filtered_dishes
    
    return dishes


async def check_dish_availability(client: httpx.AsyncClient, dish: dict, lat: float, lng: float, max_distance_km: float) -> bool:
    """Check if a dish is available at restaurants within the specified distance"""
    try:
        response = await client.get(
            "https://api.yelp.com/v3/businesses/search",
            params={
                "term": dish["name"],
                "latitude": lat,
                "longitude": lng,
                "limit": 1,
                "sort_by": "distance"
            },
            headers={"Authorization": f"Bearer {YELP_BEARER_TOKEN}"}
        )
        
        if response.status_code == 200:
            data = response.json()
            businesses = data.get("businesses", [])
            if businesses:
                distance_meters = businesses[0].get("distance", float('inf'))
                distance_km = distance_meters / 1000
                return distance_km <= max_distance_km
    except Exception as e:
        logger.warning(f"Error checking availability for {dish['name']}: {str(e)}")
    
    return False


@api_router.get("/dishes/{dish_id}", response_model=Dish)
async def get_dish(
    dish_id: str,
    current_user: User = Depends(get_current_user)
):
    dish = await db.dishes.find_one({"id": dish_id})
    if not dish:
        raise HTTPException(status_code=404, detail="Dish not found")
    return dish


@api_router.get("/dishes/{dish_id}/recipe")
async def get_dish_recipe(
    dish_id: str,
    current_user: User = Depends(get_current_user)
):
    """Get recipe for a dish - checks database first, then falls back to Spoonacular"""
    # Try to find dish by either 'id' field (UUID), numeric id, or MongoDB '_id' field
    from bson import ObjectId
    
    dish = None
    # Try MongoDB ObjectId first (most common for newly added dishes)
    try:
        dish = await db.dishes.find_one({"_id": ObjectId(dish_id)})
    except:
        pass
    
    # If not found, try by 'id' field (UUID or numeric)
    if not dish:
        dish = await db.dishes.find_one({"id": dish_id})
    
    # If still not found, try converting to int for old numeric IDs
    if not dish:
        try:
            dish = await db.dishes.find_one({"id": int(dish_id)})
        except:
            pass
    if not dish:
        raise HTTPException(status_code=404, detail="Dish not found")
    
    dish_name = dish.get("name", "")
    
    # Check if dish has a recipe in the database first
    if "recipe" in dish and dish["recipe"]:
        recipe = dish["recipe"]
        logger.info(f"✅ Returning stored recipe for {dish_name}")
        
        # Parse time strings if they exist (e.g., "25 minutes" -> 25)
        prep_time = recipe.get("prep_time", "")
        cook_time = recipe.get("cook_time", "")
        
        # Extract numeric values from time strings
        import re
        prep_minutes = 0
        cook_minutes = 0
        
        if prep_time:
            prep_match = re.search(r'(\d+)', str(prep_time))
            if prep_match:
                prep_minutes = int(prep_match.group(1))
        
        if cook_time:
            cook_match = re.search(r'(\d+)', str(cook_time))
            if cook_match:
                cook_minutes = int(cook_match.group(1))
        
        total_minutes = prep_minutes + cook_minutes if (prep_minutes or cook_minutes) else 30
        
        # Parse servings
        servings_value = recipe.get("servings", "4")
        try:
            servings_int = int(re.search(r'(\d+)', str(servings_value)).group(1)) if servings_value else 4
        except:
            servings_int = 4
        
        return {
            "dish_name": dish["name"],
            "recipe": {
                "title": dish["name"],
                "ingredients": recipe.get("ingredients", []),
                "instructions": recipe.get("instructions", []),
                "source_url": "",
                "image_url": dish.get("image_url", ""),
                "ready_in_minutes": total_minutes,
                "servings": servings_int,
                "prep_time": recipe.get("prep_time", ""),
                "cook_time": recipe.get("cook_time", ""),
                "difficulty": recipe.get("difficulty", ""),
                "from_database": True
            }
        }
    
    # Check cache for this recipe (cache recipes indefinitely since they don't change)
    cached_recipe = await recipe_cache_collection.find_one({"dish_name": dish_name})
    if cached_recipe:
        logger.info(f"💾 CACHE HIT: Recipe for {dish_name}")
        return {
            "dish_name": dish_name,
            "recipe": cached_recipe["recipe"],
            "cached": True
        }
    
    # If no recipe in database, search for the top-rated recipe using dish name from Spoonacular
    try:
        if not SPOONACULAR_API_KEY:
            raise Exception("Spoonacular API key not configured")
        
        # Track API call
        await track_api_call("Spoonacular", f"recipe_search:{dish_name}", True)
        
        # Step 1: Search for recipes by dish name, sort by popularity
        search_url = "https://api.spoonacular.com/recipes/complexSearch"
        search_params = {
            "query": dish_name,
            "number": 1,  # Get only the top result
            "sort": "popularity",  # Sort by popularity (most loved recipes)
            "addRecipeInformation": "true",
            "fillIngredients": "true",
            "apiKey": SPOONACULAR_API_KEY
        }
        
        search_response = requests.get(search_url, params=search_params, timeout=5)
        
        if search_response.status_code == 200:
            search_data = search_response.json()
            results = search_data.get("results", [])
            
            if results and len(results) > 0:
                top_recipe = results[0]
                recipe_id = top_recipe.get("id")
                
                # Step 2: Get detailed recipe information
                detail_url = f"https://api.spoonacular.com/recipes/{recipe_id}/information"
                detail_params = {
                    "apiKey": SPOONACULAR_API_KEY,
                    "includeNutrition": "false"
                }
                
                detail_response = requests.get(detail_url, params=detail_params, timeout=5)
                
                if detail_response.status_code == 200:
                    recipe_data = detail_response.json()
                    
                    logger.info(f"✅ Found top recipe for {dish_name}: {recipe_data.get('title')} (ID: {recipe_id})")
                    
                    recipe_result = {
                        "title": recipe_data.get("title", dish_name),
                        "ingredients": recipe_data.get("extendedIngredients", []),
                        "instructions": recipe_data.get("instructions", ""),
                        "source_url": recipe_data.get("sourceUrl", ""),
                        "image_url": recipe_data.get("image", dish["image_url"]),
                        "ready_in_minutes": recipe_data.get("readyInMinutes", 30),
                        "servings": recipe_data.get("servings", 4),
                        "health_score": recipe_data.get("healthScore", 0),
                        "price_per_serving": recipe_data.get("pricePerServing", 0) / 100,  # Convert cents to dollars
                        "spoonacular_score": recipe_data.get("spoonacularScore", 0)
                    }
                    
                    # Cache the recipe indefinitely (recipes don't change)
                    await recipe_cache_collection.update_one(
                        {"dish_name": dish_name},
                        {
                            "$set": {
                                "dish_name": dish_name,
                                "recipe": recipe_result,
                                "cached_at": datetime.utcnow()
                            }
                        },
                        upsert=True
                    )
                    logger.info(f"💾 CACHED: Recipe for {dish_name}")
                    
                    return {
                        "dish_name": dish["name"],
                        "recipe": recipe_result
                    }
        
        logger.warning(f"No recipe found for {dish_name} on Spoonacular")
        
    except Exception as e:
        logger.error(f"Error fetching recipe from Spoonacular: {str(e)}")
    
    # Fallback: Return basic recipe template
    return {
        "dish_name": dish["name"],
        "recipe": {
            "title": dish["name"],
            "ingredients": [],
            "instructions": f"Recipe for {dish['name']} coming soon! Check back later for detailed instructions.",
            "source_url": "",
            "image_url": dish["image_url"],
            "ready_in_minutes": 30,
            "servings": 2,
            "health_score": 0,
            "price_per_serving": 0,
            "spoonacular_score": 0
        }
    }


@api_router.get("/dishes/{dish_id}/enhanced-image")
async def get_dish_enhanced_image(
    dish_id: str,
    latitude: Optional[float] = None,
    longitude: Optional[float] = None,
    current_user: User = Depends(get_current_user)
):
    """
    Get enhanced dish image with smart fallback:
    1. Foodish (free, high-quality, authentic)
    2. Spoonacular (professional food photography)
    3. Yelp (real restaurant photos)
    4. Current image (generic fallback)
    
    Results cached for 24 hours for performance
    """
    dish = await db.dishes.find_one({"id": dish_id})
    if not dish:
        raise HTTPException(status_code=404, detail="Dish not found")
    
    dish_name = dish.get("name", "")
    fallback_url = dish.get("image_url", "")
    
    # Fetch enhanced image with parallel API calls
    result = await get_enhanced_dish_image(
        dish_name=dish_name,
        fallback_url=fallback_url,
        latitude=latitude,
        longitude=longitude
    )
    
    return result


@api_router.get("/dishes/{dish_id}/restaurants")
async def get_restaurants(
    dish_id: str,
    latitude: float,
    longitude: float,
    user_timezone: Optional[str] = None,
    current_user: User = Depends(get_current_user)
):
    """Get nearby restaurants serving this dish with delivery options"""
    dish = await db.dishes.find_one({"id": dish_id})
    if not dish:
        raise HTTPException(status_code=404, detail="Dish not found")
    
    # Create cache key based on dish, location (rounded to 2 decimals for ~1km granularity)
    cache_key = f"{dish['name']}_{round(latitude, 2)}_{round(longitude, 2)}"
    
    # Check cache (restaurants cached for 6 hours)
    cached_restaurants = await restaurant_cache_collection.find_one({"cache_key": cache_key})
    if cached_restaurants:
        cache_age = (datetime.utcnow() - cached_restaurants["cached_at"]).total_seconds() / 3600
        if cache_age < 6:  # Cache valid for 6 hours
            logger.info(f"💾 CACHE HIT: Restaurants for {dish['name']} near {latitude},{longitude} (age: {cache_age:.1f}h)")
            return cached_restaurants["restaurants"]
    
    try:
        # Track API call
        await track_api_call("Yelp", f"restaurant_search:{dish['name']}", True)
        
        # Search for restaurants using Yelp Fusion API
        headers = {"Authorization": f"Bearer {YELP_BEARER_TOKEN}"}
        params = {
            "term": dish["name"],
            "latitude": latitude,
            "longitude": longitude,
            "limit": 20,
            "sort_by": "rating",
            "categories": "restaurants"
        }
        
        response = requests.get(
            "https://api.yelp.com/v3/businesses/search",
            headers=headers,
            params=params,
            timeout=10
        )
        
        logger.info(f"📍 Found {len(response.json().get('businesses', []))} restaurants from API")
        
        if response.status_code == 200:
            data = response.json()
            businesses = data.get("businesses", [])
            
            # For each business, get detailed info including hours and delivery options
            restaurants = []
            for business in businesses[:10]:  # Limit to top 10
                try:
                    # Get business details including hours
                    detail_response = requests.get(
                        f"https://api.yelp.com/v3/businesses/{business['id']}",
                        headers=headers,
                        timeout=5
                    )
                    
                    if detail_response.status_code == 200:
                        detail_data = detail_response.json()
                        business_hours = detail_data.get("hours", [])
                        
                        # Check if restaurant is currently open
                        if business_hours and len(business_hours) > 0:
                            from datetime import datetime
                            import pytz
                            
                            # Use user's timezone if provided, otherwise detect from coordinates
                            if user_timezone:
                                try:
                                    tz = pytz.timezone(user_timezone)
                                except:
                                    # Fallback to UTC if invalid timezone
                                    tz = pytz.UTC
                            else:
                                # Fallback: detect from user's coordinates (passed as latitude/longitude params)
                                # Rough timezone mapping for US based on longitude
                                if longitude < -120:  # Pacific
                                    tz = pytz.timezone('America/Los_Angeles')
                                elif longitude < -105:  # Mountain  
                                    tz = pytz.timezone('America/Denver')
                                elif longitude < -90:  # Central
                                    tz = pytz.timezone('America/Chicago')
                                else:  # Eastern
                                    tz = pytz.timezone('America/New_York')
                            
                            # Get current time in USER'S local timezone
                            now = datetime.now(tz)
                            current_day = (now.weekday()) % 7  # 0 = Monday, 6 = Sunday (Yelp format)
                            current_time = int(now.strftime("%H%M"))  # e.g., 1430 for 2:30 PM
                            
                            # Check today's hours
                            today_hours = business_hours[0].get("open", [])
                            is_open = False
                            for hours in today_hours:
                                if hours.get("day") == current_day:
                                    start_time = int(hours.get("start", "0000"))
                                    end_time = int(hours.get("end", "2400"))
                                    
                                    # Handle overnight hours (e.g., 2200-0200)
                                    if end_time < start_time:
                                        is_open = current_time >= start_time or current_time <= end_time
                                    else:
                                        is_open = start_time <= current_time <= end_time
                                    
                                    if is_open:
                                        break
                            
                            # Don't skip closed restaurants, just mark them
                            # Users can still see them and plan to visit later
                        
                        # Extract delivery service availability
                        transactions = detail_data.get("transactions", [])
                        
                        # Build restaurant object with delivery info
                        restaurant = {
                            "id": business["id"],
                            "name": business["name"],
                            "rating": business.get("rating", 0),
                            "review_count": business.get("review_count", 0),
                            "price": business.get("price", "$$"),
                            "distance": business.get("distance", 0),
                            "image_url": business.get("image_url", ""),
                            "address": ", ".join(business.get("location", {}).get("display_address", [])),
                            "phone": business.get("phone", ""),
                            "url": business.get("url", ""),
                            "is_open": is_open if business_hours else True,  # Show as open if no hours data
                            "delivery_available": {
                                "doordash": "delivery" in transactions or "restaurant_reservation" in transactions,
                                "ubereats": "delivery" in transactions,
                                "grubhub": "delivery" in transactions
                            },
                            "hours": format_hours(business_hours) if business_hours else "Hours not available"
                        }
                        
                        # Build affiliate links with pre-filled search
                        from urllib.parse import quote
                        restaurant_search = quote(restaurant["name"])
                        
                        restaurant["delivery_links"] = {
                            "doordash": f"https://www.doordash.com/search/store/{restaurant_search}/?aff_id=YOUR_AFFILIATE_ID",
                            "ubereats": f"https://www.ubereats.com/search?q={restaurant_search}",
                            "grubhub": f"https://www.grubhub.com/search?searchTerm={restaurant_search}"
                        }
                        
                        restaurants.append(restaurant)
                        
                except Exception as e:
                    logger.error(f"Error getting details for {business.get('name')}: {str(e)}")
                    continue
            
            result = {"restaurants": restaurants} if restaurants else {"restaurants": [], "message": "No restaurants currently open and serving this dish nearby"}
            
            # Cache the results for 6 hours
            await restaurant_cache_collection.update_one(
                {"cache_key": cache_key},
                {
                    "$set": {
                        "cache_key": cache_key,
                        "dish_name": dish["name"],
                        "latitude": round(latitude, 2),
                        "longitude": round(longitude, 2),
                        "restaurants": result,
                        "cached_at": datetime.utcnow()
                    }
                },
                upsert=True
            )
            logger.info(f"💾 CACHED: Restaurants for {dish['name']} near {latitude},{longitude}")
            
            return result
        
        return {"restaurants": []}
        
    except Exception as e:
        logger.error(f"Error fetching restaurants: {str(e)}")
        raise HTTPException(status_code=500, detail="Error fetching restaurants")


def format_hours(hours_list):
    """Format Yelp hours into readable string"""
    try:
        if not hours_list or len(hours_list) == 0:
            return "Hours not available"
        
        open_hours = hours_list[0].get("open", [])
        if not open_hours:
            return "Hours not available"
        
        # Group by day
        days_map = {0: "Mon", 1: "Tue", 2: "Wed", 3: "Thu", 4: "Fri", 5: "Sat", 6: "Sun"}
        hours_by_day = {}
        
        for hour in open_hours:
            day = hour.get("day")
            start = hour.get("start", "")
            end = hour.get("end", "")
            
            if day is not None and start and end:
                # Format time (e.g., "1130" -> "11:30 AM")
                start_formatted = f"{start[:2]}:{start[2:]}"
                end_formatted = f"{end[:2]}:{end[2:]}"
                
                hours_by_day[day] = f"{start_formatted} - {end_formatted}"
        
        # Return today's hours if available
        from datetime import datetime
        today = datetime.now().weekday()
        today_yelp = (today) % 7
        
        if today_yelp in hours_by_day:
            return f"Today: {hours_by_day[today_yelp]}"
        
        return "Hours not available"
        
    except Exception as e:
        logger.error(f"Error formatting hours: {str(e)}")
        return "Hours not available"


@api_router.post("/favorites")
async def add_favorite(
    favorite: Favorite,
    current_user: User = Depends(get_current_user)
):
    await db.favorites.insert_one(favorite.dict())
    return {"message": "Favorite added successfully"}


@api_router.get("/favorites")
async def get_favorites(
    current_user: User = Depends(get_current_user)
):
    favorites = await db.favorites.find({"user_id": current_user.id}).to_list(1000)
    return favorites



# Admin API Usage Monitoring Endpoints
@api_router.get("/admin/api-usage")
async def get_api_usage(
    days: int = 7,
    current_user: User = Depends(get_current_user)
):
    """Get API usage statistics for monitoring rate limits"""
    try:
        # Get usage for last N days
        from datetime import datetime, timedelta
        start_date = (datetime.utcnow() - timedelta(days=days)).strftime("%Y-%m-%d")
        
        usage_records = await api_usage_collection.find(
            {"date": {"$gte": start_date}}
        ).sort("date", -1).to_list(days)
        
        # Calculate totals
        spoonacular_total = sum(r.get("total_calls", 0) for r in usage_records if r.get("api") == "Spoonacular")
        yelp_total = sum(r.get("total_calls", 0) for r in usage_records if r.get("api") == "Yelp")
        
        # Get today's usage
        today = datetime.utcnow().strftime("%Y-%m-%d")
        today_spoonacular = next((r for r in usage_records if r.get("date") == today and r.get("api") == "Spoonacular"), {})
        today_yelp = next((r for r in usage_records if r.get("date") == today and r.get("api") == "Yelp"), {})
        
        # Get cache statistics
        recipe_cache_count = await recipe_cache_collection.count_documents({})
        restaurant_cache_count = await restaurant_cache_collection.count_documents({})
        
        return {
            "summary": {
                "period_days": days,
                "spoonacular_calls": spoonacular_total,
                "yelp_calls": yelp_total,
                "total_calls": spoonacular_total + yelp_total
            },
            "today": {
                "date": today,
                "spoonacular": {
                    "calls": today_spoonacular.get("total_calls", 0),
                    "successful": today_spoonacular.get("successful_calls", 0),
                    "failed": today_spoonacular.get("failed_calls", 0),
                    "limit": "150 requests/day (Free Tier)"
                },
                "yelp": {
                    "calls": today_yelp.get("total_calls", 0),
                    "successful": today_yelp.get("successful_calls", 0),
                    "failed": today_yelp.get("failed_calls", 0),
                    "limit": "~167 requests/day (Trial)"
                }
            },
            "cache_stats": {
                "recipes_cached": recipe_cache_count,
                "restaurants_cached": restaurant_cache_count,
                "estimated_api_calls_saved": recipe_cache_count + restaurant_cache_count
            },
            "rate_limits": {
                "spoonacular": {
                    "free_tier": "150 requests/day",
                    "today_usage": f"{today_spoonacular.get('total_calls', 0)}/150",
                    "percentage": f"{(today_spoonacular.get('total_calls', 0) / 150 * 100):.1f}%",
                    "upgrade_needed": today_spoonacular.get('total_calls', 0) > 100
                },
                "yelp": {
                    "trial": "~167 requests/day",
                    "today_usage": f"{today_yelp.get('total_calls', 0)}/167",
                    "percentage": f"{(today_yelp.get('total_calls', 0) / 167 * 100):.1f}%",
                    "upgrade_needed": today_yelp.get('total_calls', 0) > 120
                }
            },
            "daily_breakdown": usage_records
        }
    except Exception as e:
        logger.error(f"Error getting API usage: {str(e)}")
        raise HTTPException(status_code=500, detail="Error fetching API usage stats")


@api_router.get("/admin/cache-stats")
async def get_cache_stats(current_user: User = Depends(get_current_user)):
    """Get detailed cache statistics"""
    try:
        # Recipe cache stats
        recipe_caches = await recipe_cache_collection.find().sort("cached_at", -1).limit(10).to_list(10)
        
        # Restaurant cache stats
        restaurant_caches = await restaurant_cache_collection.find().sort("cached_at", -1).limit(10).to_list(10)
        
        # Calculate cache age distribution
        now = datetime.utcnow()
        cache_ages = []
        for cache in restaurant_caches:
            age_hours = (now - cache.get("cached_at", now)).total_seconds() / 3600
            cache_ages.append(age_hours)
        
        avg_cache_age = sum(cache_ages) / len(cache_ages) if cache_ages else 0
        
        return {
            "recipes": {
                "total_cached": await recipe_cache_collection.count_documents({}),
                "recent_caches": [
                    {
                        "dish": c.get("dish_name"),
                        "cached_at": c.get("cached_at").isoformat() if c.get("cached_at") else None
                    } for c in recipe_caches
                ]
            },
            "restaurants": {
                "total_cached": await restaurant_cache_collection.count_documents({}),
                "average_cache_age_hours": round(avg_cache_age, 1),
                "recent_caches": [
                    {
                        "dish": c.get("dish_name"),
                        "location": f"{c.get('latitude')},{c.get('longitude')}",
                        "cached_at": c.get("cached_at").isoformat() if c.get("cached_at") else None,
                        "age_hours": round((now - c.get("cached_at", now)).total_seconds() / 3600, 1)
                    } for c in restaurant_caches
                ]
            },
            "effectiveness": {
                "recipe_hit_rate": "First request: API call, All subsequent: Cache",
                "restaurant_hit_rate": "Valid for 6 hours per location",
                "estimated_savings": f"~{await recipe_cache_collection.count_documents({}) + await restaurant_cache_collection.count_documents({})} API calls prevented"
            }
        }
    except Exception as e:
        logger.error(f"Error getting cache stats: {str(e)}")
        raise HTTPException(status_code=500, detail="Error fetching cache stats")


# Yelp quick search for overlay data
@api_router.get("/yelp/quick-search")
async def yelp_quick_search(
    term: str,
    latitude: float,
    longitude: float,
    current_user: User = Depends(get_current_user)
):
    """Quick Yelp search to get rating and distance for dish overlay"""
    try:
        headers = {"Authorization": f"Bearer {YELP_BEARER_TOKEN}"}
        params = {
            "term": term,
            "latitude": latitude,
            "longitude": longitude,
            "limit": 1,
            "sort_by": "rating"
        }
        
        response = requests.get(
            "https://api.yelp.com/v3/businesses/search",
            headers=headers,
            params=params,
            timeout=3
        )
        
        if response.status_code == 200:
            data = response.json()
            businesses = data.get("businesses", [])
            
            if businesses:
                business = businesses[0]
                distance_meters = business.get("distance", 0)
                distance_miles = round(distance_meters * 0.000621371, 1)  # Convert to miles
                
                return {
                    "rating": business.get("rating", 0),
                    "distance": distance_miles
                }
        
        return {"rating": None, "distance": None}
        
    except Exception as e:
        logger.error(f"Quick Yelp search error: {str(e)}")
        return {"rating": None, "distance": None}


# Mount API router
app.include_router(api_router)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)
