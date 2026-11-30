"""Mini-Courier Planner: integrated DAA capstone application."""
from pathlib import Path
from time import perf_counter
from algorithms.sorting import merge_sort
from algorithms.knapsack import knapsack
from algorithms.graph import build_graph, dijkstra, reconstruct_path
from algorithms.tsp import build_distance_matrix, nearest_neighbor_route
from data_loader import load_dataset

ROOT = Path(__file__).resolve().parent


def choose_dataset():
    print("\nChoose dataset:\n1. Small demonstration\n2. Large demonstration")
    choice = input("Selection [1/2]: ").strip()
    return ROOT / "data" / ("large" if choice == "2" else "small")


def show_parcels(parcels):
    print(f"{'ID':<7}{'Destination':<20}{'Weight':>9}{'Priority':>10}{'Deadline':>11}{'Value':>9}")
    print("-" * 66)
    for p in parcels:
        print(f"{p['parcel_id']:<7}{p['destination']:<20}{p['weight']:>9}{p['priority']:>10}{p['deadline']:>11}{p['value']:>9}")


def run_planner(folder):
    parcels, roads, vehicle = load_dataset(folder)
    graph = build_graph(roads)
    print("\n" + "=" * 68 + "\n                 MINI-COURIER PLANNER\n" + "=" * 68)
    print(f"Dataset: {folder.name.upper()} | Parcels: {len(parcels)} | Road links: {len(roads)}")
    print(f"Depot: {vehicle['depot']} | Vehicle capacity: {vehicle['capacity']} kg")
    print("\n[1] INCOMING PARCELS")
    show_parcels(parcels)

    t0 = perf_counter(); sorted_parcels = merge_sort(parcels); sort_time = perf_counter() - t0
    print("\n[2] PRIORITIZED PARCELS (Merge Sort: priority, then deadline)")
    show_parcels(sorted_parcels)

    t0 = perf_counter(); packing = knapsack(sorted_parcels, vehicle["capacity"]); knapsack_time = perf_counter() - t0
    selected = packing["selected"]
    print("\n[3] OPTIMIZED PACKING PLAN (0/1 Knapsack DP)")
    show_parcels(selected)
    print(f"Loaded: {len(selected)} parcels | Weight: {packing['total_weight']}/{packing['capacity']} kg | Total value: Rs. {packing['total_value']}")

    destinations = list(dict.fromkeys(p["destination"] for p in selected))
    depot = vehicle["depot"]
    if destinations:
        t0 = perf_counter(); distances, previous = dijkstra(graph, depot); dijkstra_time = perf_counter() - t0
        print("\n[4] DIJKSTRA SHORTEST PATHS FROM DEPOT")
        for destination in destinations:
            path = reconstruct_path(previous, depot, destination)
            print(f"{depot} -> {destination}: {' -> '.join(path) if path else 'unreachable'} ({distances[destination]:.1f} km)")
        locations = list(dict.fromkeys([depot] + destinations))
        t0 = perf_counter(); matrix = build_distance_matrix(graph, locations); route, route_distance = nearest_neighbor_route(matrix, depot, destinations); tsp_time = perf_counter() - t0
    else:
        dijkstra_time = tsp_time = 0.0
        route, route_distance = [depot, depot], 0.0
    print("\n[5] DELIVERY TOUR (Nearest Neighbor TSP approximation)")
    print(" -> ".join(route))
    print(f"Total estimated road distance: {route_distance:.1f} km")

    print("\n[6] EXECUTION TIME SUMMARY")
    for label, seconds in [("Merge Sort", sort_time), ("0/1 Knapsack DP", knapsack_time), ("Dijkstra", dijkstra_time), ("Distance matrix + TSP", tsp_time)]:
        print(f"{label:<25}: {seconds * 1000:10.4f} ms")
    print("\nNOTE: TSP Nearest Neighbor is an approximation; it does not guarantee the globally shortest tour.")
    print("Deadlines are used for parcel ordering, not guaranteed arrival-time scheduling.")
    return {"sort": sort_time, "knapsack": knapsack_time, "dijkstra": dijkstra_time, "tsp": tsp_time}


def main():
    folder = choose_dataset()
    try:
        run_planner(folder)
    except (ValueError, OSError, KeyError) as exc:
        print(f"\nCould not complete planning: {exc}")
    input("\nPress Enter to exit...")


if __name__ == "__main__":
    main()
