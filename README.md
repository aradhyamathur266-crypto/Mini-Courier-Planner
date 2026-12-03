
<h1 align="center">Mini-Courier Planner</h1>

<p align="center">
An intelligent courier planning system that integrates parcel prioritization,
capacity-constrained package selection, shortest-path computation and delivery
route optimization using fundamental algorithm design techniques.
</p>

<p align="center">
  <img src="results/delivery_route.png" width="80%" alt="Delivery Route Visualization">
</p>

<p align="center">
  <b>4 Parcels Selected &nbsp; | &nbsp; 100% Vehicle Utilization &nbsp; | &nbsp; 30 km Delivery Route</b>
</p>

<details>
<summary><b>View Complete Execution Output</b></summary>

<br>

**Part 1 — Dataset and Algorithm Processing**

<img src="screenshots/execution_part_1.png" width="100%">

**Part 2 — Package Selection and Route Optimization**

<img src="screenshots/execution_part_2.png" width="100%">

**Final Execution Summary**

<img src="screenshots/execution_summary.png" width="80%">

[Complete Execution Report](results/delivery_report.txt)

</details>

<details>
<summary><b>View Performance and Scalability Graphs</b></summary>

<br>

**Combined Runtime Comparison**

<img src="results/runtime_comparison.png" width="90%">

**Individual Algorithm Performance**

<img src="results/individual_performance.png" width="90%">

[Runtime Dataset](results/runtime_results.csv)

</details>

---

## 1. Problem Statement

Courier delivery systems must efficiently manage parcels with different weights,
priorities and deadlines while operating under limited vehicle capacity and
varying road distances.

Mini-Courier Planner addresses these challenges through a sequential
algorithmic approach that maximizes the total priority of selected parcels
and generates an efficient delivery route across a weighted road network.

## 2. How It Works

Given a collection of parcels, a vehicle capacity and a connected road
network, the system performs four major operations:

**1. Parcel Prioritization — Merge Sort**

Incoming parcels are sorted according to their delivery deadlines.
For equal deadlines, parcels with higher priority scores are placed first.
Merge Sort uses the Divide and Conquer technique to efficiently organize
the delivery queue.

**2. Optimal Package Selection — 0/1 Knapsack**

Dynamic Programming determines the combination of parcels that maximizes
the total priority score without exceeding the vehicle's weight capacity.
The program also displays the complete DP table and reconstructs the
selected parcel combination.

**3. Shortest Path Computation — Dijkstra's Algorithm**

The road network is represented as an undirected weighted graph.
Dijkstra's Algorithm uses a priority queue to calculate the shortest
distances and corresponding paths between locations.

**4. Delivery Route Planning — Nearest Neighbour TSP**

Starting from the warehouse, the algorithm repeatedly visits the nearest
unvisited delivery destination using shortest-path distances.
After covering all selected destinations, the vehicle returns to the warehouse.

This greedy heuristic produces an approximate delivery route without
guaranteeing a globally optimal TSP solution.

### Algorithm Complexity

| Algorithm | Design Technique | Time Complexity | Space Complexity |
|---|---|---|---|
| Merge Sort | Divide and Conquer | O(n log n) | O(n) |
| 0/1 Knapsack | Dynamic Programming | O(nW) | O(nW) |
| Dijkstra | Greedy | O((V + E) log V) | O(V + E) |
| Nearest Neighbour TSP | Greedy Heuristic | O((k + 1)(V + E) log V + k²) | O(V + E + kV) |

*n: parcels, W: vehicle capacity, V: vertices, E: edges, k: selected destinations.*

## 3. System Workflow

```mermaid
flowchart LR
    A[Input Dataset] --> B[Validation]
    B --> C[Merge Sort]
    C --> D[Knapsack]
    D --> E[Dijkstra]
    E --> F[Nearest Neighbour TSP]
    F --> G[Delivery Results]
```

## 4. Project Structure

```text
Mini-Courier-Planner/
├── algorithms/              # Core algorithm implementations
│   ├── sorting.py           # Merge Sort
│   ├── knapsack.py          # Dynamic Programming
│   ├── dijkstra.py          # Shortest-path computation
│   └── tsp.py               # Delivery route optimization
├── data/
│   └── dataset.json         # Parcels and road network
├── utils/
│   ├── validation.py        # Dataset validation
│   └── visualization.py     # Graph visualization
├── tests/
│   ├── performance.py       # Runtime benchmarking
│   └── test_cases.py        # Advanced correctness tests
├── results/                 # Reports, graphs and runtime data
├── screenshots/             # Execution and testing evidence
├── main.py                  # Application entry point
├── requirements.txt         # Project dependencies
└── README.md                # Project documentation
```

## 5. Setup and Execution

**Requirements:** 
Python 3.10 or newer
Standard library only for all core algorithms and unit tests
matplotlib for route maps, packing charts, benchmark plots, and terminal screenshot proofs

```

Execute the following commands from the project root:

| Command | Description |
|---|---|
| `python main.py` | Run the courier planning system |
| `python -m tests.performance` | Generate runtime benchmarks and graphs |
| `python -m tests.test_cases` | Execute advanced test cases |

## 6. Sample Dataset and Results

The default dataset contains six parcels, seven locations and ten
undirected road connections, with a maximum vehicle capacity of 15 kg.

| Parcel | Destination | Weight | Priority | Deadline |
|---|---|---:|---:|---:|
| P1 | A | 4 kg | 8 | 2h |
| P2 | B | 6 kg | 10 | 1h |
| P3 | C | 3 kg | 5 | 4h |
| P4 | D | 5 kg | 7 | 3h |
| P5 | E | 2 kg | 4 | 5h |
| P6 | F | 4 kg | 9 | 2h |

### Optimization Results

| Parameter | Result |
|---|---|
| Selected Parcels | P6, P1, P4, P5 |
| Deferred Parcels | P2, P3 |
| Vehicle Load | 15 / 15 kg |
| Maximum Priority Score | 28 |
| Vehicle Utilization | 100% |
| Total Travel Distance | 30 km |

**Delivery Sequence**

```text
Warehouse → A → D → E → F → Warehouse
```

**Actual Road Path**

```text
Warehouse → A → B → D → E → F → D → B → Warehouse
```

The system achieves full vehicle capacity utilization while maximizing
the total priority score of the selected parcels.

## 7. Performance Testing and Scalability

Performance is evaluated using four randomly generated dataset categories.
A fixed random seed supports reproducible dataset generation, and the
median runtime of five executions is recorded for each algorithm.

| Dataset | Parcels | Locations | Vehicle Capacity |
|---|---:|---:|---:|
| Small | 10 | 11 | 30 kg |
| Medium | 50 | 51 | 150 kg |
| Large | 100 | 101 | 300 kg |
| Extra Large | 200 | 201 | 600 kg |

The benchmarks demonstrate the effect of increasing dataset sizes on
sorting, Dynamic Programming, shortest-path computation and route planning.

<details>
<summary><b>Performance Benchmark Output</b></summary>

<br>

<img src="screenshots/performance_output.png" width="100%">

</details>

**Generated Files:** [Runtime CSV](results/runtime_results.csv) ·
[Performance Report](results/performance_report.txt) ·
[Runtime Comparison](results/runtime_comparison.png) ·
[Individual Graphs](results/individual_performance.png)

## 8. Testing and Validation

The project includes four basic correctness checks and ten advanced
test cases covering normal, boundary and invalid input conditions.

| Test Category | Coverage |
|---|---|
| Sorting | Empty parcel list, deadline and priority ordering |
| Package Selection | Zero, sufficient and insufficient capacity |
| Graph Processing | Unreachable destinations |
| Route Optimization | Single, empty and duplicate destinations |
| Input Validation | Negative road distances |

<details>
<summary><b>Advanced Test Execution Report</b></summary>

<br>

<img src="screenshots/test_output.png" width="90%">

</details>

[View Complete Test Report](results/test_report.txt)

## 9. Assignment Phase Mapping

| Phase | Implementation | Evidence |
|---|---|---|
| Phase 1 — Problem Design and Planning | Dataset configuration and road network | [Dataset](data/dataset.json) |
| Phase 2 — Package Prioritization and Box Filling | Merge Sort and 0/1 Knapsack | [Sorting](algorithms/sorting.py), [Knapsack](algorithms/knapsack.py) |
| Phase 3 — Route Maker and Graph Processing | Dijkstra and Nearest Neighbour TSP | [Route Visualization](results/delivery_route.png) |
| Phase 4 — Performance Testing and Optimization | Benchmarking and correctness testing | [Runtime Results](results/runtime_results.csv), [Tests](tests/test_cases.py) |
| Phase 5 — Final Report and Demonstration | Integrated application and execution evidence | [Execution Report](results/delivery_report.txt), [Screenshots](screenshots/) |



**Name:** Aradhya Mathur
**RollNo:** 2501410029
**Course:** B.Tech CSE (Cybersecurity), Sem 3, Sec A
**Subject:** Design and Analysis of Algorithms (ETCCDA302)  

