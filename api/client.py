import requests
from config import API_KEY, API_HOST

BASE_URL = f"https://{API_HOST}"

HEADERS = {
    "x-rapidapi-key": API_KEY,
    "x-rapidapi-host": API_HOST,
    "Content-Type": "application/json"
}

def get(endpoint):
    url = f"{BASE_URL}/{endpoint}"

    response = requests.get(url, headers=HEADERS)
    response.raise_for_status()

    return response.json()