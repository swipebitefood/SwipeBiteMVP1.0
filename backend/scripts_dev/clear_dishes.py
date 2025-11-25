import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
import os
from dotenv import load_dotenv
from pathlib import Path

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

mongo_url = os.environ['MONGO_URL']
db_name = os.environ['DB_NAME']

async def clear_dishes():
    client = AsyncIOMotorClient(mongo_url)
    db = client[db_name]
    result = await db.dishes.delete_many({})
    print(f"✅ Deleted {result.deleted_count} dishes from database")
    client.close()

if __name__ == "__main__":
    asyncio.run(clear_dishes())
