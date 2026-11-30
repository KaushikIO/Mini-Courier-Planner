"""Weighted undirected road graph and Dijkstra shortest paths."""
import heapq


def build_graph(roads):
    graph = {}
    for road in roads:
        a, b, distance = road["location_a"], road["location_b"], float(road["distance"])
        if distance < 0:
            raise ValueError("Road distances cannot be negative")
        graph.setdefault(a, []).append((b, distance))
        graph.setdefault(b, []).append((a, distance))
    return graph


def dijkstra(graph, start):
    if start not in graph:
        raise ValueError(f"Unknown starting location: {start}")
    distances = {node: float("inf") for node in graph}
    previous = {node: None for node in graph}
    distances[start] = 0
    queue = [(0, start)]
    while queue:
        distance, node = heapq.heappop(queue)
        if distance != distances[node]:
            continue
        for neighbor, weight in graph[node]:
            candidate = distance + weight
            if candidate < distances[neighbor]:
                distances[neighbor], previous[neighbor] = candidate, node
                heapq.heappush(queue, (candidate, neighbor))
    return distances, previous


def reconstruct_path(previous, start, end):
    if end not in previous:
        return []
    path, node = [], end
    while node is not None:
        path.append(node)
        if node == start:
            break
        node = previous[node]
    if not path or path[-1] != start:
        return []
    return list(reversed(path))
