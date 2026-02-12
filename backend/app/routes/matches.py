# routes
from fastapi import APIRouter
from datetime import date

from app.clients.api_football_client import get_fixtures


router = APIRouter(prefix="/matches")

@router.get("/2024")
def get_season_matches():
    # today = date.today().isoformat()

    data = get_fixtures(
        league_id=39,   # Premier League (example)
        season=2024,
    )

    return data