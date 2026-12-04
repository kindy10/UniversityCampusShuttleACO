
"""
Tests for the Ant Colony Optimization algorithm.
"""

import numpy as np

from data.coordinates import CAMPUS_STOPS
from core.distance_matrix import build_distance_matrix
from core.ant_algorithm import optimize_route


def main():
    # Retrieve the real road-distance matrix.
    result = build_distance_matrix(CAMPUS_STOPS)
    distances = result["distance_matrix"]

    # Run the ACO algorithm.
    aco_result = optimize_route(
        distance_matrix=distances,
        n_ants=20,
        n_iterations=100,
        alpha=1.0,
        beta=2.0,
        evaporation_rate=0.5,
        start_node=0,
        random_seed=42,
    )

    route = aco_result["best_route"]
    best_distance = aco_result["best_distance"]
    convergence = aco_result["convergence_history"]

    print("\n========== ACO RESULTS ==========")

    print("Best route:", route)
    print(f"Best distance: {best_distance / 1000:.3f} km")

    print("Number of iterations:", len(convergence))

    print(
        "First iteration distance:",
        f"{convergence[0] / 1000:.3f} km",
    )

    print(
        "Final best distance:",
        f"{convergence[-1] / 1000:.3f} km",
    )

    # Verify that every stop is visited exactly once.
    visited_stops = route[:-1]

    assert len(visited_stops) == len(CAMPUS_STOPS)
    assert len(set(visited_stops)) == len(CAMPUS_STOPS)

    # Verify that the route returns to its starting point.
    assert route[0] == route[-1] == 0

    # Verify that the convergence history never gets worse.
    assert all(
        convergence[i] <= convergence[i - 1]
        for i in range(1, len(convergence))
    )

    print("\nAll ACO checks passed!")


if __name__ == "__main__":
    main()
