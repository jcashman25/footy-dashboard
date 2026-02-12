from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import router as api_router

# Load environment variables from .env file
import os
from dotenv import load_dotenv
load_dotenv()

API_KEY = os.getenv("API_FOOTBALL_KEY")


# Entry point for the FastAPI application
app = FastAPI()

@app.get("/")
def root():
    return {"message": "Footy Dashboard API is running!"}

# Add middleware for CORS to allow frontend to access the API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # during dev, allow all — later restrict this
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include the API router
app.include_router(api_router)
