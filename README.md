
<div align="center">

# 📦 Mini-Courier Planner

### Intelligent Delivery Optimization System

An algorithm-driven courier planning system for efficient parcel prioritization, optimal vehicle loading, shortest-path computation and delivery route optimization.

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Algorithms](https://img.shields.io/badge/Algorithms-Design%20%26%20Analysis-2563EB?style=for-the-badge)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualization-orange?style=for-the-badge)
![NetworkX](https://img.shields.io/badge/NetworkX-Graph%20Processing-green?style=for-the-badge)

**Design and Analysis of Algorithms | Academic Capstone Project**

</div>

---

## 📑 Table of Contents

- [Project Overview](#project-overview)
- [Problem Statement](#problem-statement)
- [Project Objectives](#project-objectives)
- [Key Features](#key-features)
- [Algorithms Used](#algorithms-used)
- [System Workflow](#system-workflow)
- [Repository Structure](#repository-structure)
- [Dataset Configuration](#dataset-configuration)
- [Installation and Execution](#installation-and-execution)
- [Execution Results](#execution-results)
- [Route Visualization](#route-visualization)
- [Performance Analysis](#performance-analysis)
- [Complexity Analysis](#complexity-analysis)
- [Testing and Validation](#testing-and-validation)
- [Final Results](#final-results)
- [Limitations and Future Scope](#limitations-and-future-scope)
- [Conclusion](#conclusion)

---

## Project Overview

Mini-Courier Planner is a Python-based delivery optimization system developed to demonstrate the practical application of fundamental algorithm design techniques in courier and logistics management.

The system processes incoming parcels, prioritizes deliveries according to deadlines and priority scores, selects an optimal combination of parcels within the vehicle's capacity, computes shortest paths across a road network and generates an efficient delivery route.

The project integrates four major algorithmic approaches:

- Divide and Conquer
- Dynamic Programming
- Graph Algorithms
- Greedy Optimization

It also includes graphical route visualization, automated correctness testing, input validation and performance benchmarking across multiple dataset sizes.

---

## Problem Statement

Courier delivery systems frequently encounter challenges such as limited vehicle capacity, varying parcel priorities, delivery deadlines and inefficient route selection.

Design and implement an intelligent courier planning system that addresses parcel prioritization, capacity-constrained package selection, shortest-path computation and delivery route optimization while evaluating the efficiency and scalability of the implemented algorithms.

---

## Project Objectives

- Prioritize incoming parcels based on delivery deadlines and priority scores.
- Maximize the total priority of selected parcels without exceeding vehicle capacity.
- Determine shortest paths between locations in a weighted road network.
- Generate an efficient delivery route covering selected destinations.
- Evaluate algorithm correctness, execution time and scalability through systematic testing.

---

## Key Features

| Feature | Description |
|---|---|
| Parcel Prioritization | Organizes parcels according to deadline and priority |
| Optimal Package Selection | Maximizes total parcel priority within vehicle capacity |
| Dynamic Programming Table | Displays intermediate Knapsack computations |
| Graph Processing | Represents the city road network using an adjacency list |
| Shortest Path Computation | Calculates minimum distances from the warehouse |
| Route Optimization | Generates a delivery route using the Nearest Neighbour heuristic |
| Route Visualization | Graphically represents the road network and selected delivery route |
| Performance Benchmarking | Measures algorithm execution times across four dataset categories |
| Input Validation | Detects invalid dataset configurations |
| Automated Testing | Verifies algorithm correctness and handles edge cases |
| Report Generation | Stores execution reports, runtime data and graphical results |

---

## Algorithms Used

### 1. Merge Sort — Parcel Prioritization

**Algorithmic Technique:** Divide and Conquer

Merge Sort organizes incoming parcels according to their delivery urgency.

The sorting criteria are:

1. Earlier delivery deadlines are prioritized.
2. If deadlines are equal, parcels with higher priority scores are placed first.

The algorithm recursively divides the parcel list into smaller sublists and merges them in sorted order.

**Pseudocode**

```text
MERGE_SORT(parcels):
    If size of parcels <= 1:
        Return parcels

    Divide parcels into left and right halves

    Recursively sort both halves

    Merge using deadline and priority

    Return sorted parcels
```

**Time Complexity:** O(n log n)

**Implementation:** [sorting.py](algorithms/sorting.py)

---

### 2. 0/1 Knapsack — Optimal Package Selection

**Algorithmic Technique:** Dynamic Programming

Each parcel has an associated weight and priority score. The objective is to select a combination of parcels that maximizes the total priority without exceeding the vehicle's maximum carrying capacity.

Each parcel can either be selected completely or excluded.

The Dynamic Programming recurrence is:

```text
If weight[i] <= capacity:

    DP[i][capacity] = max(
        DP[i-1][capacity],
        priority[i] + DP[i-1][capacity-weight[i]]
    )

Otherwise:

    DP[i][capacity] = DP[i-1][capacity]
```

The optimal parcel combination is reconstructed by tracing the completed DP table.

The system also displays the DP table during execution to demonstrate intermediate optimization decisions.

**Time Complexity:** O(nW)

**Implementation:** [knapsack.py](algorithms/knapsack.py)

---

### 3. Dijkstra's Algorithm — Shortest Path Computation

**Algorithmic Technique:** Greedy Graph Algorithm

The city road network is represented as an undirected weighted graph, where:

- Vertices represent delivery locations and the warehouse.
- Edges represent roads connecting locations.
- Edge weights represent travel distances.

Dijkstra's Algorithm computes the shortest distance from a source location to all reachable vertices using a priority queue.

**Pseudocode**

```text
DIJKSTRA(graph, source):
    Initialize all distances to infinity
    Set source distance to zero
    Insert source into priority queue

    While priority queue is not empty:
        Extract vertex with minimum distance

        For each neighbouring vertex:
            Calculate alternative distance

            If alternative distance is smaller:
                Update distance and parent
                Insert updated vertex into queue

    Return distances and parents
```

**Time Complexity:** O((V + E) log V)

**Implementation:** [dijkstra.py](algorithms/dijkstra.py)

---

### 4. Nearest Neighbour TSP — Delivery Route Optimization

**Algorithmic Technique:** Greedy Heuristic

The Travelling Salesman Problem is approached using the Nearest Neighbour heuristic.

Starting from the warehouse, the algorithm repeatedly selects the nearest unvisited delivery destination using shortest-path distances.

After visiting all selected destinations, the vehicle returns to the warehouse.

**Pseudocode**

```text
NEAREST_NEIGHBOUR(graph, warehouse, destinations):
    Set current location to warehouse

    While unvisited destinations remain:
        Calculate shortest distances
        Select nearest unvisited destination
        Add destination to route
        Update current location

    Return to warehouse

    Return route and total distance
```

The algorithm generates an efficient approximate route rather than guaranteeing the globally optimal TSP solution.

**Implementation:** [tsp.py](algorithms/tsp.py)

---

## System Workflow

```mermaid
flowchart TD
    A[Load Parcel and Road Dataset] --> B[Validate Input]
    B --> C[Build City Road Network]
    C --> D[Merge Sort - Parcel Prioritization]
    D --> E[0/1 Knapsack - Package Selection]
    E --> F[Dijkstra - Shortest Paths]
    F --> G[Nearest Neighbour TSP]
    G --> H[Optimized Delivery Route]
    H --> I[Route Visualization]
    H --> J[Final Delivery Summary]
    K[Performance Testing] --> L[Runtime Analysis]
    L --> M[CSV Reports and Charts]
```

---

## Repository Structure

```text
Mini-Courier-Planner/
│
├── algorithms/
│   ├── __init__.py
│   ├── sorting.py
│   ├── knapsack.py
│   ├── dijkstra.py
│   └── tsp.py
│
├── data/
│   └── dataset.json
│
├── utils/
│   ├── __init__.py
│   ├── validation.py
│   └── visualization.py
│
├── tests/
│   ├── __init__.py
│   ├── performance.py
│   └── test_cases.py
│
├── results/
│   ├── delivery_route.png
│   ├── individual_performance.png
│   ├── runtime_comparison.png
│   ├── runtime_results.csv
│   ├── delivery_report.txt
│   ├── performance_report.txt
│   └── test_report.txt
│
├── screenshots/
│   ├── execution_part_1.png
│   ├── execution_part_2.png
│   ├── execution_summary.png
│   ├── performance_output.png
│   └── test_output.png
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

The modular architecture separates algorithm implementations, datasets, utility functions, testing modules and generated results to improve maintainability and readability.

---

## Dataset Configuration

The system uses a structured JSON dataset containing parcel information, vehicle capacity, warehouse location and road connections.

**Dataset:** [dataset.json](data/dataset.json)

### Parcel Information

| Parcel ID | Destination | Weight (kg) | Priority | Deadline (hours) |
|---|---|---:|---:|---:|
| P1 | A | 4 | 8 | 2 |
| P2 | B | 6 | 10 | 1 |
| P3 | C | 3 | 5 | 4 |
| P4 | D | 5 | 7 | 3 |
| P5 | E | 2 | 4 | 5 |
| P6 | F | 4 | 9 | 2 |

### Vehicle and Network Configuration

| Parameter | Value |
|---|---|
| Starting Location | Warehouse |
| Vehicle Capacity | 15 kg |
| Total Parcels | 6 |
| Total Locations | 7 |
| Road Connections | 10 |
| Graph Type | Undirected Weighted Graph |

---

## Installation and Execution

### Prerequisites

- Python 3
- pip package manager
- Git (for cloning the repository)

### Step 1: Clone the Repository

```bash
git clone https://github.com/aradhyamathur266-crypto/Mini-Courier-Planner.git
cd Mini-Courier-Planner
```

### Step 2: Create a Virtual Environment (Optional)

```bash
python -m venv .venv
```

Activate on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 3: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 4: Run the Courier Planner

```bash
python main.py
```

### Step 5: Run Performance Analysis

```bash
python -m tests.performance
```

### Step 6: Run Advanced Test Cases

```bash
python -m tests.test_cases
```

All commands should be executed from the project root directory.

---

## Execution Results

The following screenshots demonstrate the complete execution of the courier planning system.

### Execution — Part 1

<p align="center">
    <img src="screenshots/execution_part_1.png" width="90%" alt="Courier Planner Execution Part 1">
</p>

### Execution — Part 2

<p align="center">
    <img src="screenshots/execution_part_2.png" width="90%" alt="Courier Planner Execution Part 2">
</p>

### Final Execution Summary

<p align="center">
    <img src="screenshots/execution_summary.png" width="90%" alt="Final Delivery Summary">
</p>

**Complete execution report:** [View Delivery Report](results/delivery_report.txt)

---

## Route Visualization

The delivery route is visualized using NetworkX and Matplotlib.

The visualization highlights the warehouse, selected delivery destinations, other network locations and the roads used by the generated delivery route.

<p align="center">
    <img src="results/delivery_route.png" width="85%" alt="Optimized Delivery Route">
</p>

### Visualization Legend

| Representation | Meaning |
|---|---|
| Orange Node | Warehouse |
| Green Node | Selected Delivery Destination |
| Grey Node | Other Network Location |
| Blue Edge | Selected Delivery Route |
| Edge Label | Road Distance |

### Generated Delivery Route

```text
Warehouse → A → D → E → F → Warehouse
```

**Total Travel Distance: 30 km**

---

## Performance Analysis

The performance of the implemented algorithms is evaluated using randomly generated datasets of increasing sizes.

A fixed random seed is used to support reproducible dataset generation. Each algorithm is executed five times, and the median execution time is recorded in milliseconds.

### Dataset Categories

| Dataset | Parcels | Locations | Vehicle Capacity |
|---|---:|---:|---:|
| Small | 10 | 11 | 30 kg |
| Medium | 50 | 51 | 150 kg |
| Large | 100 | 101 | 300 kg |
| Extra Large | 200 | 201 | 600 kg |

### Performance Benchmark Output

<p align="center">
    <img src="screenshots/performance_output.png" width="90%" alt="Performance Benchmark Output">
</p>

### Combined Runtime Comparison

<p align="center">
    <img src="results/runtime_comparison.png" width="85%" alt="Algorithm Runtime Comparison">
</p>

The combined graph compares the execution times of all four algorithms across the selected dataset categories.

### Individual Algorithm Performance

<p align="center">
    <img src="results/individual_performance.png" width="90%" alt="Individual Algorithm Performance">
</p>

Individual graphs provide a clearer representation of how each algorithm's execution time changes as the dataset size increases.

### Performance Observations

- Merge Sort has an efficient asymptotic growth rate of O(n log n).
- Knapsack execution time depends on both the number of parcels and vehicle capacity.
- Dijkstra's performance depends on the number of vertices and edges in the graph.
- Nearest Neighbour TSP requires repeated shortest-path computations as the number of selected destinations increases.
- Actual execution times depend on the dataset, hardware and runtime environment.

**Generated Performance Files**

- [Runtime Results CSV](results/runtime_results.csv)
- [Performance Report](results/performance_report.txt)
- [Combined Runtime Graph](results/runtime_comparison.png)
- [Individual Performance Graphs](results/individual_performance.png)

---

## Complexity Analysis

| Algorithm | Technique | Time Complexity | Space Complexity |
|---|---|---|---|
| Merge Sort | Divide and Conquer | O(n log n) | O(n) |
| 0/1 Knapsack | Dynamic Programming | O(nW) | O(nW) |
| Dijkstra | Greedy / Graph | O((V + E) log V) | O(V + E) |
| Nearest Neighbour TSP | Greedy Heuristic | O((k + 1)(V + E) log V + k²) | O(V + E + kV) |

Where:

- **n** = Number of parcels
- **W** = Vehicle capacity
- **V** = Number of graph vertices
- **E** = Number of graph edges
- **k** = Number of selected delivery destinations

The TSP complexity includes repeated Dijkstra computations and destination selection.

---

## Testing and Validation

The project includes basic correctness verification and ten advanced test cases covering normal conditions, boundary conditions and invalid inputs.

### Basic Correctness Verification

| Algorithm | Verification |
|---|---|
| Merge Sort | Correct deadline and priority ordering |
| 0/1 Knapsack | Optimal package selection |
| Dijkstra | Correct shortest-path distance |
| Nearest Neighbour TSP | Valid delivery route and distance |

### Advanced Test Cases

| Test ID | Test Scenario | Expected Result |
|---|---|---|
| T01 | Empty parcel list | Returns empty list |
| T02 | Deadline and priority ordering | Correct sorting order |
| T03 | Zero vehicle capacity | No parcels selected |
| T04 | Sufficient vehicle capacity | All parcels selected |
| T05 | Insufficient vehicle capacity | No overweight selection |
| T06 | Unreachable destination | Infinite distance |
| T07 | Single destination route | Valid round trip |
| T08 | Empty delivery route | Zero travel distance |
| T09 | Duplicate destinations | Avoids repeated delivery stops |
| T10 | Negative road distance | Rejects invalid input |

### Advanced Testing Output

<p align="center">
    <img src="screenshots/test_output.png" width="85%" alt="Advanced Test Report">
</p>

### Input Validation

The validation module checks important dataset constraints, including:

- Required dataset fields
- Valid vehicle capacity
- Positive parcel weights
- Valid priority scores and deadlines
- Unique parcel identifiers
- Valid warehouse and destination locations
- Positive road distances

**Complete test report:** [View Test Report](results/test_report.txt)

---

## Final Results

The courier planner generates the following results for the sample dataset:

| Parameter | Result |
|---|---|
| Total Incoming Parcels | 6 |
| Selected Parcels | 4 |
| Deferred Parcels | 2 |
| Selected Parcel IDs | P6, P1, P4, P5 |
| Deferred Parcel IDs | P2, P3 |
| Maximum Vehicle Capacity | 15 kg |
| Total Selected Weight | 15 kg |
| Vehicle Utilization | 100% |
| Maximum Priority Score | 28 |
| Total Travel Distance | 30 km |

### Final Delivery Sequence

```text
Warehouse → A → D → E → F → Warehouse
```

The system achieves complete vehicle capacity utilization while maximizing the total priority score of selected parcels and generating an approximate delivery route through their destinations.

---

## Limitations and Future Scope

### Current Limitations

- The system considers a single delivery vehicle.
- Road distances are static.
- Real-time traffic conditions are not considered.
- The Nearest Neighbour heuristic does not guarantee a globally optimal route.
- Delivery deadlines influence parcel prioritization but are not enforced as route constraints.

### Future Enhancements

- Multi-vehicle delivery optimization.
- Real-time traffic and mapping integration.
- Time-window-based delivery scheduling.
- Alternative route optimization algorithms.
- Interactive web-based delivery dashboard.
- Dynamic parcel and road network updates.

---

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core application development |
| JSON | Structured dataset storage |
| NetworkX | Graph representation and visualization |
| Matplotlib | Route and performance visualization |
| heapq | Priority queue for Dijkstra's Algorithm |
| CSV | Runtime result storage |
| Git and GitHub | Version control and project documentation |

---

## Conclusion

Mini-Courier Planner demonstrates how multiple algorithm design techniques can be integrated to address practical courier and logistics optimization challenges.

By combining Merge Sort, 0/1 Knapsack, Dijkstra's Algorithm and the Nearest Neighbour TSP heuristic, the system provides a structured approach to parcel prioritization, capacity optimization, shortest-path computation and delivery route planning.

The project further demonstrates the importance of algorithm correctness, complexity analysis, modular programming, performance evaluation and graphical representation in developing efficient computational solutions.

---

## Academic Information

| Parameter | Details |
|---|---|
| Project | Mini-Courier Planner |
| Course | Design and Analysis of Algorithms |
| Course Code | ETCCDA302 |
| Programme | B.Tech Computer Science and Engineering |
| Specialization | Cybersecurity |
| University | K.R. Mangalam University |
| Faculty | Dr. Shweta Agarwal |
| Project Type | Individual Capstone Project |

---

## Developer

**Aradhya Mathur**

B.Tech Computer Science and Engineering (Cybersecurity)

K.R. Mangalam University

[GitHub Profile](https://github.com/aradhyamathur266-crypto)

---

<div align="center">

**Mini-Courier Planner**

*Applying algorithmic intelligence to efficient delivery planning.*

Developed as part of the Design and Analysis of Algorithms Capstone Project.

</div>
