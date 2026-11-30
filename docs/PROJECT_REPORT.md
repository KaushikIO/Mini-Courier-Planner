# Mini-Courier Planner — Project Report

## 1. Problem definition

The Mini-Courier Planner models a courier service that receives parcels for multiple delivery points. A vehicle has a fixed carrying capacity. The system must prioritize parcels, select a valuable feasible load, calculate shortest road paths and propose an ordered delivery tour.

## 2. Data design

Each parcel has an ID, destination, weight, priority, deadline and value. Each road is an undirected connection between two locations with a distance. Vehicle data contains its capacity and depot. Two datasets are supplied: a small demonstration dataset and a larger test dataset.

## 3. Algorithm design

### 3.1 Merge Sort

Parcels are ordered by ascending priority number, then ascending deadline, then parcel ID. Merge Sort divides the list, sorts both halves recursively and merges them. Its time complexity is O(n log n), with O(n) auxiliary space.

### 3.2 0/1 Knapsack using Dynamic Programming

For each parcel and each capacity from zero through W, the DP recurrence compares excluding the parcel with including it when it fits:

`DP[i][c] = max(DP[i-1][c], value[i] + DP[i-1][c-weight[i]])` when the parcel fits; otherwise `DP[i][c] = DP[i-1][c]`.

The table takes O(nW) time and O(nW) space. Backtracking identifies the selected parcels. The objective is maximum total parcel value without exceeding capacity.

### 3.3 Dijkstra's shortest path

The road network is represented as an adjacency list. Dijkstra's algorithm uses a min-priority queue to repeatedly process the currently closest location and relax its outgoing edges. With a binary heap, the usual complexity is O((V+E) log V). A predecessor map reconstructs paths.

### 3.4 Nearest Neighbor TSP approximation

Starting at the depot, the algorithm repeatedly visits the nearest unvisited delivery location, then returns to the depot. Distances between stops are shortest-road distances computed using Dijkstra. After the distance matrix is available, the greedy selection is O(k²). It is an approximation and may not produce the globally shortest tour.

## 4. Integrated workflow

1. Load and validate parcel, road and vehicle data.
2. Sort parcels by priority and deadline.
3. Apply 0/1 Knapsack to select a maximum-value feasible load.
4. Extract the unique destinations of selected parcels.
5. Run Dijkstra from the depot and reconstruct paths to destinations.
6. Build shortest-path distances between the depot and selected stops.
7. Apply Nearest Neighbor to create a depot-to-depot tour.
8. Display the packing plan, route length and measured execution times.

## 5. Testing

Run `python tests.py`. Tests cover sorting order, agreement between the two sorting implementations, input preservation, Knapsack optimum and zero capacity, Dijkstra distance and path reconstruction, TSP depot return, and loading both sample datasets.

## 6. Performance evaluation

Run `python performance/benchmarking.py`. The script measures Merge Sort and Insertion Sort over increasing parcel counts and Knapsack on bounded samples. It writes measured observations to `results/runtime_results.csv` and generates charts if Matplotlib is installed. Timings depend on the computer and should be interpreted as experimental observations, not universal constants.

## 7. Limitations and future scope

The current model plans one trip for one vehicle. Deadlines influence sorting but are not validated against estimated arrival times. Nearest Neighbor is greedy and may miss a better tour. Future work could include arrival-time feasibility, multiple vehicles, multiple trips, directed roads, traffic-aware distances and local-search improvements such as 2-opt.

## 8. Execution

Install dependencies with `python -m pip install -r requirements.txt`, run `python main.py`, run tests with `python tests.py`, and generate benchmark evidence with `python performance/benchmarking.py`.
