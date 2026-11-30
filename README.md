
# Mini-Courier Planner

An intelligent courier planning and delivery optimization system developed using Python as a Design and Analysis of Algorithms (DAA) Capstone Project.

**Institution:** K.R. Mangalam University

**Course:** Design and Analysis of Algorithms (ETCCDA302)

**Faculty:** Dr. Shweta Agarwal

## 1. Problem Statement

Design and implement a courier planning system that prioritizes parcels, optimizes package selection within vehicle capacity, calculates shortest delivery paths and generates an efficient delivery route using algorithmic techniques.

## 2. Objectives

- Prioritize parcels based on deadlines and priority scores.
- Maximize parcel priority within the available vehicle capacity.
- Calculate shortest paths between delivery locations.
- Generate an efficient approximate delivery route.
- Analyse algorithm performance using different dataset sizes.

## 3. Algorithms Used

| Algorithm | Technique | Purpose |
|---|---|---|
| Merge Sort | Divide and Conquer | Parcel prioritization |
| 0/1 Knapsack | Dynamic Programming | Optimal parcel selection |
| Dijkstra | Greedy | Shortest path calculation |
| Nearest Neighbour TSP | Greedy Approximation | Delivery route optimization |

## 4. System Workflow

1. Load parcel information and road network from the JSON dataset.
2. Sort parcels according to deadlines and priority.
3. Select parcels using the 0/1 Knapsack algorithm.
4. Represent delivery locations using a weighted undirected graph.
5. Calculate shortest paths using Dijkstra's algorithm.
6. Generate a delivery route using Nearest Neighbour TSP.
7. Display the final delivery report.
8. Measure execution times and generate performance charts.

## 5. Technologies Used

- Python
- JSON
- Matplotlib
- Heap Queue
- CSV
- Visual Studio Code
- GitHub

## 6. Project Structure

- main.py — Integrated courier planning application
- sorting.py — Merge Sort implementation
- knapsack.py — Dynamic Programming implementation
- dijkstra.py — Graph construction and shortest paths
- tsp.py — Nearest Neighbour route optimization
- performance.py — Correctness and performance testing
- dataset.json — Sample input dataset
- requirements.txt — Project dependencies
- results/ — Runtime data, charts and screenshots

## 7. Complexity Analysis

| Algorithm | Time Complexity | Space Complexity |
|---|---|---|
| Merge Sort | O(n log n) | O(n) |
| 0/1 Knapsack | O(nW) | O(nW) |
| Dijkstra | O((V+E) log V) | O(V+E) |
| Integrated TSP | O((k+1)(V+E) log V + k²) | O(V+E+k+L) |

Where n represents the number of parcels, W represents vehicle capacity, V represents vertices, E represents edges, k represents selected delivery locations and L represents the length of the reconstructed road path.

## 8. Sample Results

| Parameter | Result |
|---|---|
| Total parcels | 6 |
| Selected parcels | 4 |
| Vehicle capacity | 15 kg |
| Total selected