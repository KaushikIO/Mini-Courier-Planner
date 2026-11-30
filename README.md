# Mini-Courier Planner

**DAA Capstone | Design & Analysis of Algorithms | Python**

An integrated courier-planning prototype that prioritizes parcels, chooses a high-value load within vehicle capacity, computes shortest paths, creates an approximate delivery tour, and benchmarks algorithm runtimes.

## Algorithms

| Requirement | Implementation | Complexity |
|---|---|---|
| Parcel prioritization | Merge Sort by priority, deadline, parcel ID | O(n log n) time, O(n) auxiliary space |
| Sorting comparison | Insertion Sort benchmark | O(n²) worst-case time, O(1) auxiliary space |
| Package selection | 0/1 Knapsack dynamic programming | O(nW) time and O(nW) space |
| Individual shortest paths | Dijkstra with a binary heap | O((V+E) log V) time |
| Overall delivery tour | Nearest Neighbor TSP approximation using shortest-path distances | O(k²) after distance matrix construction |
| Performance | `perf_counter`, CSV output and Matplotlib charts | Depends on tested input sizes |

Here, n is the number of parcels, W is integer vehicle capacity, V is the number of locations, E is the number of roads, and k is the number of delivery stops.

## Requirements

- Python 3.9 or newer
- Matplotlib for charts (optional for the core application)

Install chart dependency:

```bash
python -m pip install -r requirements.txt
```

## Run the application

From this folder:

```bash
python main.py
```

Choose dataset 1 (small) or 2 (large). The application prints parcel data, sorted parcels, the optimized packing plan, Dijkstra paths, the approximate route and execution times.

## Run tests and benchmarks

```bash
python tests.py
python performance/benchmarking.py
```

The benchmark creates `results/runtime_results.csv` and, when Matplotlib is installed, PNG charts. Runtime values are measured on the machine executing the benchmark; they are not fixed or fabricated values.

## Dataset format

Each dataset directory contains:
- `parcels.csv`: `parcel_id,destination,weight,priority,deadline,value`
- `roads.csv`: `location_a,location_b,distance` (undirected road distances)
- `vehicle.json`: integer `capacity` and `depot`

Weights, capacity and values are modeled as integers to support the DP table. Distances can be decimal values.

## Planning assumptions and limitations

- Priority 1 is the most urgent. Deadline is an ordering field; this prototype does not simulate arrival times or guarantee every deadline is met.
- Knapsack maximizes total parcel value under the capacity constraint. Sorting is a separate prioritization view and does not force the Knapsack selection order.
- Roads are modeled as undirected weighted edges.
- Dijkstra computes shortest paths from the depot; the TSP approximation uses shortest-path distances between selected destinations.
- Nearest Neighbor is a heuristic and does not guarantee the globally optimal tour.
- One vehicle and one delivery trip are modeled.

## Project structure

```text
Mini-Courier-Planner/
├── main.py
├── data_loader.py
├── algorithms/
│   ├── sorting.py
│   ├── knapsack.py
│   ├── graph.py
│   └── tsp.py
├── performance/benchmarking.py
├── data/{small,large}/
├── results/
├── docs/PROJECT_REPORT.md
├── tests.py
└── requirements.txt
```
