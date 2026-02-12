import os
import requests

API_KEY = os.getenv("API_FOOTBALL_KEY")
BASE_URL = "https://v3.football.api-sports.io"


HEADERS = {
    "x-apisports-key": API_KEY
}

def get_fixtures(league_id: int, season: int, date: str | None = None):
    params = {
        "league": league_id,
        "season": season,
    }
    if date:
        params["date"] = date

    print("HEADERS:", HEADERS)

    response = requests.get(
        f"{BASE_URL}/fixtures",
        headers=HEADERS,
        params=params,
        timeout=10,
    )
    response.raise_for_status()
    return response.json()
