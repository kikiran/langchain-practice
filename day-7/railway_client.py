import requests
from config import RAILRADAR_API_KEY, RAILRADAR_API_URL


def railway_get(endpoint: str, params: dict = None) -> dict:

    if params is None:
        params = {}

    # Add the API key to the parameters
    params['api_key'] = RAILRADAR_API_KEY

    # Construct the full URL
    url = f"{RAILRADAR_API_URL}{endpoint}"

    headers = {
        "Authorization": f"Bearer {RAILRADAR_API_KEY}",
        "Accept": "application/json",
        "Content-Type": "application/json",
    }

    # Make the GET request
    response = requests.get(url, params=params, headers=headers)

    result = response.json()

    if not result.get("success"):
        raise RuntimeError(
            result.get("error", "RailRadar API request failed")
        )

    # Raise an exception if the request was unsuccessful
    response.raise_for_status()

    return result["data"]

