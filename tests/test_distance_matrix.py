
"""
Basic integration test for the OSRM road-distance matrix.
"""

from data.coordinates import CAMPUS_STOPS
from core.distance_matrix import build_distance_matrix


def main():
    result = build_distance_matrix(CAMPUS_STOPS)

    distances = result["distance_matrix"]
    durations = result["duration_matrix"]

    print("Distance matrix shape:", distances.shape)
    print("Duration matrix shape:", durations.shape)

    print("\nDriving distances (km):")
    print(distances / 1000)

    print("\nDriving durations (minutes):")
    print(durations / 60)

    print("\nDistance from first stop to second stop:")
    print(f"{distances[0][1]:.2f} meters")


if __name__ == "__main__":
    main()
