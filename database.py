from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv
import os

load_dotenv()

MONGO_URL = os.getenv("MONGODB_URL")
DATABASE_NAME = os.getenv("DATABASE_NAME")
MAIN_DOCUMENT_ID = "69d22b80d6c931e7559396f1"

client = AsyncIOMotorClient(MONGO_URL)
database = client[DATABASE_NAME]

users_collection = database["users"]
items_collection = database["items"]
content_collection = database["fragments"]