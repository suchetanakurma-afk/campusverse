from fastapi import FastAPI
from app.database.database import db

app = FastAPI(
    title="CampusVerse API",
    description="Backend API for CampusVerse - Digital Twin for a Smart Campus",
    version="1.0.0"
)

@app.get("/")
async def home():
    return {
        "message": "Welcome to CampusVerse API!",
        "database": "MongoDB Connected Successfully!"
    }

@app.get("/health")
async def health():
    return {
        "status": "Backend is running successfully!"
    }