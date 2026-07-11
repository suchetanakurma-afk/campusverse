import os
from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# Get MongoDB connection string
MONGODB_URL = os.getenv("MONGODB_URL")

# Connect to MongoDB Atlas
client = AsyncIOMotorClient(MONGODB_URL)

# Select the database
db = client["campusverse"]

print("✅ MongoDB Connected Successfully!")