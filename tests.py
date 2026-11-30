"""Automated correctness tests for Mini-Courier Planner."""
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from algorithms.sorting import merge_sort, insertion_sort
from algorithms.knapsack import knapsack
from algorithms.graph import build_graph, dijkstra, reconstruct_path
from algorithms.tsp import build_distance_matrix, nearest_neighbor_route
from data_loader import load_dataset

class TestCourierPlanner(unittest.TestCase):
    def setUp(self):
        self.parcels = [
            {"parcel_id":"P1","destination":"A","weight":4,"priority":2,"deadline":8,"value":40},
            {"parcel_id":"P2","destination":"B","weight":3,"priority":1,"deadline":5,"value":50},
            {"parcel_id":"P3","destination":"A","weight":2,"priority":1,"deadline":3,"value":30},
        ]
    def test_sorting_order_and_input_unchanged(self):
        original = list(self.parcels)
        self.assertEqual([p["parcel_id"] for p in merge_sort(self.parcels)], ["P3","P2","P1"])
        self.assertEqual(merge_sort(self.parcels), insertion_sort(self.parcels))
        self.assertEqual(self.parcels, original)
    def test_knapsack_optimum(self):
        result = knapsack(self.parcels, 5)
        self.assertEqual(result["total_weight"], 5)
        self.assertEqual(result["total_value"], 80)
        self.assertEqual({p["parcel_id"] for p in result["selected"]}, {"P2","P3"})
    def test_knapsack_zero_capacity(self):
        self.assertEqual(knapsack(self.parcels, 0)["total_value"], 0)
    def test_dijkstra_and_path(self):
        graph = build_graph([{"location_a":"D","location_b":"A","distance":4},
                             {"location_a":"A","location_b":"B","distance":2},
                             {"location_a":"D","location_b":"B","distance":10}])
        dist, prev = dijkstra(graph, "D")
        self.assertEqual(dist["B"], 6)
        self.assertEqual(reconstruct_path(prev, "D", "B"), ["D","A","B"])
    def test_tsp_returns_to_depot(self):
        graph = build_graph([{"location_a":"D","location_b":"A","distance":2},
                             {"location_a":"A","location_b":"B","distance":3},
                             {"location_a":"B","location_b":"D","distance":4}])
        matrix = build_distance_matrix(graph, ["D","A","B"])
        route, distance = nearest_neighbor_route(matrix, "D", ["A","B"])
        self.assertEqual(route[0], "D"); self.assertEqual(route[-1], "D")
        self.assertGreater(distance, 0)
    def test_sample_datasets_load(self):
        root = Path(__file__).resolve().parent
        for name in ("small", "large"):
            parcels, roads, vehicle = load_dataset(root / "data" / name)
            self.assertTrue(parcels); self.assertTrue(roads); self.assertGreater(vehicle["capacity"], 0)

if __name__ == "__main__":
    unittest.main(verbosity=2)
