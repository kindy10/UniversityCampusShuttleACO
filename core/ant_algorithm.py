
"""
Ant Colony Optimization (ACO) for the campus shuttle routing problem.

The algorithm searches for a short closed route that:
- Starts at a selected stop.
- Visits every other stop exactly once.
- Returns to the starting stop.

The objective is to minimize total road distance.
"""

import numpy as np


def _validate_inputs(
    distance_matrix,
    n_ants,
    n_iterations,
    alpha,
    beta,
    evaporation_rate,
    q,
    start_node,
):
    """Validate the distance matrix and ACO parameters."""

    matrix = np.asarray(distance_matrix, dtype=float)

    if matrix.ndim != 2 or matrix.shape[0] != matrix.shape[1]:
        raise ValueError("Distance matrix must be square.")

    n_stops = matrix.shape[0]

    if n_stops < 2:
        raise ValueError("At least two stops are required.")

    if not np.isfinite(matrix).all():
        raise ValueError("Distance matrix contains invalid values.")

    if np.any(matrix < 0):
        raise ValueError("Distances cannot be negative.")

    if n_ants < 1 or n_iterations < 1:
        raise ValueError("Number of ants and iterations must be positive.")

    if alpha < 0 or beta < 0:
        raise ValueError("Alpha and beta cannot be negative.")

    if not 0 < evaporation_rate < 1:
        raise ValueError("Evaporation rate must be between 0 and 1.")

    if q <= 0:
        raise ValueError("Q must be greater than zero.")

    if not 0 <= start_node < n_stops:
        raise ValueError("Invalid starting node.")

    # A route between two different stops must have positive distance.
    off_diagonal = matrix.copy()
    np.fill_diagonal(off_diagonal, 1.0)

    if np.any(off_diagonal <= 0):
        raise ValueError("Distances between different stops must be positive.")

    return matrix


def _select_next_node(
    current_node,
    unvisited,
    pheromone,
    distance_matrix,
    alpha,
    beta,
    rng,
):
    """
    Select the next stop using pheromone and distance information.

    Higher pheromone and shorter distance increase selection probability.
    """

    candidates = np.array(list(unvisited), dtype=int)

    pheromone_values = pheromone[current_node, candidates]
    distances = distance_matrix[current_node, candidates]

    # Calculate the attractiveness of each candidate.
    heuristic_values = 1.0 / distances

    probabilities = (
        np.power(pheromone_values, alpha)
        * np.power(heuristic_values, beta)
    )

    total = probabilities.sum()

    # Fall back to random selection if probabilities are invalid.
    if not np.isfinite(total) or total <= 0:
        return int(rng.choice(candidates))

    probabilities /= total

    return int(rng.choice(candidates, p=probabilities))


def _construct_route(
    distance_matrix,
    pheromone,
    alpha,
    beta,
    start_node,
    rng,
):
    """Construct one complete closed route for a single ant."""

    n_stops = len(distance_matrix)

    route = [start_node]
    unvisited = set(range(n_stops))
    unvisited.remove(start_node)

    current_node = start_node

    # Visit every stop exactly once.
    while unvisited:
        next_node = _select_next_node(
            current_node,
            unvisited,
            pheromone,
            distance_matrix,
            alpha,
            beta,
            rng,
        )

        route.append(next_node)
        unvisited.remove(next_node)
        current_node = next_node

    # Return to the starting point to complete the tour.
    route.append(start_node)

    return route


def _calculate_route_distance(route, distance_matrix):
    """Calculate the total distance of a closed route."""

    return sum(
        distance_matrix[route[i], route[i + 1]]
        for i in range(len(route) - 1)
    )


def optimize_route(
    distance_matrix,
    n_ants=20,
    n_iterations=100,
    alpha=1.0,
    beta=2.0,
    evaporation_rate=0.5,
    q=1.0,
    start_node=0,
    random_seed=None,
):
    """
    Find a short closed route using Ant Colony Optimization.

    Args:
        distance_matrix: Square matrix of road distances in meters.
        n_ants: Number of ants constructing routes per iteration.
        n_iterations: Number of optimization iterations.
        alpha: Importance of pheromone information.
        beta: Importance of distance heuristic.
        evaporation_rate: Fraction of pheromone evaporated per iteration.
        q: Pheromone deposit constant.
        start_node: Index of the starting stop.
        random_seed: Optional seed for reproducible results.

    Returns:
        dict: Best route, total distance, and convergence history.
    """

    distances = _validate_inputs(
        distance_matrix,
        n_ants,
        n_iterations,
        alpha,
        beta,
        evaporation_rate,
        q,
        start_node,
    )

    n_stops = len(distances)
    rng = np.random.default_rng(random_seed)

    # Initialize pheromone equally on all possible edges.
    pheromone = np.ones((n_stops, n_stops), dtype=float)
    np.fill_diagonal(pheromone, 0.0)

    best_route = None
    best_distance = float("inf")
    convergence_history = []

    for iteration in range(n_iterations):
        iteration_best_route = None
        iteration_best_distance = float("inf")

        # Each ant constructs a complete route.
        for _ in range(n_ants):
            route = _construct_route(
                distances,
                pheromone,
                alpha,
                beta,
                start_node,
                rng,
            )

            route_distance = _calculate_route_distance(
                route,
                distances,
            )

            if route_distance < iteration_best_distance:
                iteration_best_distance = route_distance
                iteration_best_route = route

            if route_distance < best_distance:
                best_distance = route_distance
                best_route = route

        # Evaporate existing pheromone.
        pheromone *= (1.0 - evaporation_rate)

        # The iteration's best route reinforces its edges.
        deposit = q / iteration_best_distance

        for i in range(len(iteration_best_route) - 1):
            from_node = iteration_best_route[i]
            to_node = iteration_best_route[i + 1]
            pheromone[from_node, to_node] += deposit

        # Record the best distance found so far.
        convergence_history.append(best_distance)

        print(
            f"Iteration {iteration + 1}/{n_iterations} "
            f"| Best distance: {best_distance:.2f} meters"
        )

    return {
        "best_route": best_route,
        "best_distance": best_distance,
        "convergence_history": convergence_history,
    }
