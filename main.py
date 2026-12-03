import json
import time
from pathlib import Path

from algorithms.sorting import merge_sort
from algorithms.knapsack import knapsack
from algorithms.dijkstra import build_graph, dijkstra, reconstruct_path
from algorithms.tsp import nearest_neighbour
from utils.visualization import visualize_route
from utils.validation import validate_dataset


def main():

    dataset = Path(__file__).parent / "data" / "dataset.json"

    with open(dataset, "r") as file:
        data = json.load(file)

    validate_dataset(data)

    parcels = data["parcels"]
    capacity = data["vehicle_capacity"]
    warehouse = data["warehouse"]
    graph = build_graph(data["roads"])

    runtimes = {}

    print("=" * 65)
    print("             MINI-COURIER PLANNER")
    print("       Intelligent Delivery Optimization System")
    print("=" * 65)

    print(f"\nTotal Parcels: {len(parcels)}")
    print(f"Vehicle Capacity: {capacity} kg")
    print(f"Starting Location: {warehouse}")

    # PHASE 1: Parcel Prioritization

    start = time.perf_counter()
    sorted_parcels = merge_sort(parcels)
    runtimes["Merge Sort"] = time.perf_counter() - start

    print("\n1. PARCEL PRIORITIZATION - MERGE SORT")
    print("-" * 65)

    print(f"{'ID':<10}{'Destination':<15}{'Weight':<10}"
          f"{'Priority':<10}{'Deadline'}")

    for p in sorted_parcels:
        print(f"{p['id']:<10}{p['destination']:<15}"
              f"{p['weight']:<10}{p['priority']:<10}"
              f"{p['deadline']}")

    # PHASE 2: Package Selection

    start = time.perf_counter()

    selected, weight, priority = knapsack(
        sorted_parcels, capacity
    )

    runtimes["Knapsack"] = time.perf_counter() - start

    print("\n2. OPTIMAL PACKAGE SELECTION - 0/1 KNAPSACK")
    print("-" * 65)

    for p in selected:
        print(f"{p['id']} | Destination: {p['destination']} "
              f"| Weight: {p['weight']} kg "
              f"| Priority: {p['priority']}")

    selected_ids = {p["id"] for p in selected}

    rejected = [
        p["id"] for p in parcels
        if p["id"] not in selected_ids
    ]

    print(f"\nSelected Parcels: {len(selected)}")
    print(f"Deferred Parcels: {', '.join(rejected) or 'None'}")
    print(f"Total Weight: {weight} kg")
    print(f"Maximum Priority Score: {priority}")
    print(f"Remaining Capacity: {capacity - weight} kg")
    print(f"Capacity Utilization: {weight / capacity * 100:.2f}%")

    # PHASE 3: Shortest Path Calculation

    start = time.perf_counter()

    distances, parents = dijkstra(graph, warehouse)

    runtimes["Dijkstra"] = time.perf_counter() - start

    print("\n3. SHORTEST PATHS - DIJKSTRA'S ALGORITHM")
    print("-" * 65)

    for node in sorted(distances):
        if node == warehouse:
            continue

        if distances[node] == float("inf"):
            print(f"{node}: Unreachable")
        else:
            path = reconstruct_path(parents, node)

            print(f"{node}: {distances[node]} km | "
                  f"{' -> '.join(path)}")

    # PHASE 4: Delivery Route Optimization

    destinations = [
        p["destination"] for p in selected
    ]

    start = time.perf_counter()

    route, total_distance, detailed_path = nearest_neighbour(
        graph, warehouse, destinations
    )

    runtimes["Nearest Neighbour TSP"] = (
        time.perf_counter() - start
    )

    print("\n4. DELIVERY ROUTE - TSP APPROXIMATION")
    print("-" * 65)

    print("Delivery Stops:")
    print(" -> ".join(route))

    print("\nActual Road Path:")
    print(" -> ".join(detailed_path))

    print(f"\nTotal Travel Distance: {total_distance} km")
    visualize_route(
        data["roads"],
        warehouse,
        selected,
        detailed_path,
        total_distance
    )
    # PHASE 5: Performance Analysis

    print("\n5. ALGORITHM PERFORMANCE REPORT")
    print("-" * 65)

    for algorithm, runtime in runtimes.items():
        print(f"{algorithm:<25}: {runtime * 1000:.6f} ms")

    print("\nTIME COMPLEXITY")
    print("-" * 65)

    print("Merge Sort       : O(n log n)")
    print("0/1 Knapsack     : O(nW)")
    print("Dijkstra         : O((V + E) log V)")
    print("Integrated TSP   : O((k+1)(V+E) log V + k^2)")

    print("\nFINAL DELIVERY SUMMARY")
    print("-" * 65)

    print(f"Parcels Selected: {len(selected)}/{len(parcels)}")
    print(f"Vehicle Load: {weight}/{capacity} kg")
    print(f"Total Priority: {priority}")
    print(f"Delivery Distance: {total_distance} km")

    print("\nCourier Planning Completed Successfully!")
    print("=" * 65)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, TypeError, OSError) as error:
        print(f"\nError: {error}")