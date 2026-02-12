# contains entry point for the FastAPI application
from dotenv import load_dotenv
from fastapi import FastAPI

load_dotenv()

from app.routes.matches import router as match_router

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Footy Dashboard API is running!"}

app.include_router(match_router)
