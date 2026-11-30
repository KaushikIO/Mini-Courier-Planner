"""Nearest-neighbor TSP approximation using Dijkstra distances between stops."""
from .graph import dijkstra


def build_distance_matrix(graph, locations):
    matrix = {}
    for source in locations:
        distances, _ = dijkstra(graph, source)
        matrix[source] = {target: distances.get(target, float("inf")) for target in locations}
    return matrix


def nearest_neighbor_route(matrix, depot, destinations):
    """Greedy tour starting/ending at depot; returns route and total road distance."""
    unvisited = set(destinations) - {depot}
    if depot not in matrix:
        raise ValueError("Depot is missing from distance matrix")
    route, total, current = [depot], 0.0, depot
    while unvisited:
        reachable = [(matrix[current].get(node, float("inf")), node) for node in unvisited]
        distance, next_stop = min(reachable)
        if distance == float("inf"):
            raise ValueError(f"Some delivery points are unreachable from {current}: {sorted(unvisited)}")
        total += distance
        route.append(next_stop)
        unvisited.remove(next_stop)
        current = next_stop
    return_distance = matrix[current].get(depot, float("inf"))
    if return_distance == float("inf"):
        raise ValueError(f"No return path from {current} to depot {depot}")
    total += return_distance
    route.append(depot)
    return route, total
