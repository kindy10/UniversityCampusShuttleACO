
"""
Interactive campus shuttle route map.

Uses OSRM to retrieve the actual driving route
and Folium to display it on an interactive map.
"""

import requests
import folium


OSRM_ROUTE_URL = "https://router.project-osrm.org/route/v1/driving"


def create_route_map(stops: list, route: list):
    """Create a Folium map displaying the optimized driving route."""

    if not route or len(route) < 2:
        raise ValueError("The route must contain at least two stops.")

    # Build the ordered coordinate list expected by OSRM.
    coordinates = ";".join(
        f"{stops[index]['longitude']},{stops[index]['latitude']}"
        for index in route
    )

    response = requests.get(
        f"{OSRM_ROUTE_URL}/{coordinates}",
        params={
            "overview": "full",
            "geometries": "geojson",
            "steps": "false",
        },
        timeout=60,
    )
    response.raise_for_status()

    data = response.json()

    if data.get("code") != "Ok" or not data.get("routes"):
        raise RuntimeError("OSRM could not calculate the driving route.")

    road_route = data["routes"][0]

    # Create a map centered around the first stop.
    first_stop = stops[route[0]]

    campus_map = folium.Map(
        location=[
            first_stop["latitude"],
            first_stop["longitude"],
        ],
        zoom_start=14,
        tiles="OpenStreetMap",
    )

    # Add a marker for every stop in the optimized route.
    for position, stop_index in enumerate(route[:-1]):
        stop = stops[stop_index]

        folium.Marker(
            location=[
                stop["latitude"],
                stop["longitude"],
            ],
            popup=f"{position + 1}. {stop['name']}",
            tooltip=stop["name"],
            icon=folium.Icon(
                color="green" if position == 0 else "blue",
                icon="info-sign",
            ),
        ).add_to(campus_map)

    # Draw the actual road geometry returned by OSRM.
    road_coordinates = [
        [latitude, longitude]
        for longitude, latitude
        in road_route["geometry"]["coordinates"]
    ]

    folium.PolyLine(
        locations=road_coordinates,
        color="blue",
        weight=5,
        opacity=0.8,
        tooltip="Optimized shuttle driving route",
    ).add_to(campus_map)

    # Add a separate marker for the final return to the starting stop.
    final_stop = stops[route[-1]]

    folium.Marker(
        location=[
            final_stop["latitude"],
            final_stop["longitude"],
        ],
        popup=f"Return: {final_stop['name']}",
        tooltip="Return to starting stop",
        icon=folium.Icon(color="red", icon="flag"),
    ).add_to(campus_map)

    # Automatically fit the map around all route coordinates.
    campus_map.fit_bounds(road_coordinates)

    return campus_map
