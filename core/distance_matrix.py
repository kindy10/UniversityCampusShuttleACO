
"""
Road distance matrix using the OSRM Table API.

Calculates driving distances and travel durations
between all campus shuttle stops.
"""

import requests
import numpy as np


OSRM_TABLE_URL = "https://router.project-osrm.org/table/v1/driving"


def build_distance_matrix(stops: list) -> dict:
    """
    Build road-distance and duration matrices for campus stops.

    Args:
        stops: List of campus stops containing latitude and longitude.

    Returns:
        dict: Distance matrix in meters and duration matrix in seconds.

    Raises:
        ValueError: If fewer than two stops are provided.
        RuntimeError: If OSRM cannot calculate the matrix.
        requests.RequestException: If the HTTP request fails.
    """

    if len(stops) < 2:
        raise ValueError("At least two stops are required.")

    # OSRM expects coordinates in longitude,latitude order.
    coordinates = ";".join(
        f"{stop['longitude']},{stop['latitude']}"
        for stop in stops
    )

    url = f"{OSRM_TABLE_URL}/{coordinates}"

    response = requests.get(
        url,
        params={"annotations": "distance,duration"},
        timeout=60,
    )

    response.raise_for_status()
    data = response.json()

    if data.get("code") != "Ok":
        raise RuntimeError(
            f"OSRM request failed: {data.get('message', 'Unknown error')}"
        )

    distances = data.get("distances")
    durations = data.get("durations")

    if distances is None or durations is None:
        raise RuntimeError("OSRM did not return complete matrices.")

    # Convert the returned matrices into NumPy arrays.
    distance_matrix = np.array(distances, dtype=float)
    duration_matrix = np.array(durations, dtype=float)

    expected_shape = (len(stops), len(stops))

    if distance_matrix.shape != expected_shape:
        raise RuntimeError("Unexpected distance matrix dimensions.")

    if duration_matrix.shape != expected_shape:
        raise RuntimeError("Unexpected duration matrix dimensions.")

    # Reject locations that cannot be connected by a driving route.
    if np.isnan(distance_matrix).any() or np.isnan(duration_matrix).any():
        raise RuntimeError(
            "Some stops cannot be connected by a driving route. "
            "Check their coordinates."
        )

    return {
        "distance_matrix": distance_matrix,
        "duration_matrix": duration_matrix,
    }
