import requests
from functools import lru_cache


@lru_cache(maxsize=20)
def fetch_headline_count(query, api_key):
    if not api_key:
        return {
            "success": False,
            "count": 0,
            "message": "News API key is not configured."
        }

    url = "https://newsapi.org/v2/everything"

    parameters = {
        "q": query,
        "apiKey": api_key,
        "pageSize": 100
    }

    try:
        response = requests.get(
            url,
            params=parameters,
            timeout=10
        )

        response.raise_for_status()

        result = response.json()

        return {
            "success": True,
            "count": result.get("totalResults", 0),
            "message": "News fetched successfully."
        }

    except requests.RequestException:
        return {
            "success": False,
            "count": 0,
            "message": "Unable to connect to the news service."
        }