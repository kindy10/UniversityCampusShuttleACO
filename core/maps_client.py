
"""
OpenStreetMap geocoding integration.

Uses the public Nominatim service to find coordinates.
No API key or Google Cloud billing is required.
"""

import requests


NOMINATIM_URL = "https://nominatim.openstreetmap.org/search"

HEADERS = {
    "User-Agent": "UniversityCampusShuttleACO/1.0 (student project)"
}


def geocode_address(address: str) -> dict:
    """
    Find the coordinates of a campus location using Nominatim.
    """
    if not address or not address.strip():
        raise ValueError("Address cannot be empty.")

    response = requests.get(
        NOMINATIM_URL,
        params={
            "q": address,
            "format": "jsonv2",
            "limit": 1,
            "countrycodes": "tr",
        },
        headers=HEADERS,
        timeout=20,
    )

    response.raise_for_status()
    results = response.json()

    if not results:
        raise ValueError(f"No location found for: {address}")

    result = results[0]

    return {
        "formatted_address": result["display_name"],
        "latitude": float(result["lat"]),
        "longitude": float(result["lon"]),
        "place_id": result["osm_id"],
    }
