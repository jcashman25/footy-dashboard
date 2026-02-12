# Routes for the FastAPI application
from fastapi import APIRouter, Query
from datetime import datetime
import requests
import os

router = APIRouter(prefix="/api")

# def get_today_matches():
#     # Placeholder - replace with API call to API-Football
#     return {"matches": ["Match 1", "Match 2", "Match 3"]}

@router.get("/matches/today")
def get_today_matches(league: int = Query(...)):
    headers = {
        "x-apisports-key": os.getenv("API_FOOTBALL_KEY"),
    }

    # Example: today’s Premier League fixtures
    url = "https://v3.football.api-sports.io/fixtures"
    params = {
        "date": datetime.now().strftime("%Y-%m-%d"),
        "league": league  # e.g., 39 for Premier League
    }

    response = requests.get(url, headers=headers, params=params)

    if response.status_code != 200:
        return {"error": "Failed to fetch data", "status": response.status_code}

    data = response.json()

    # Return only what we care about
    matches = []
    for fixture in data["response"]:
        match = {
            "teams": f"{fixture['teams']['home']['name']} vs {fixture['teams']['away']['name']}",
            "time": fixture['fixture']['date'],
            "venue": fixture['fixture']['venue']['name']
        }
        matches.append(match)

    return {"matches": matches}