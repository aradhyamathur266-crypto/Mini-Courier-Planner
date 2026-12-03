import json
import time
from pathlib import Path

from algorithms.sorting import merge_sort
from algorithms.knapsack import knapsack
from algorithms.dijkstra import build_graph, dijkstra, reconstruct_path
from algorithms.tsp import nearest_neighbour
from utils.visualization import visualize_route
from utils.validation import validate_dataset


def display_parcels(parcels, ranked=False):

    for i, p in enumerate(parcels, 1):

        prefix = f"#{i}: " if ranked else ""

        print(
            f"  {prefix}Parcel({p['id']} -> {p['destination']} | "
            f"Weight: {p['weight']}kg, "
            f"Priority: {p['priority']}, "
            f"Due in: {p['deadline']}h)"
        )

def main():

    dataset = Path(__file__).parent / "data" / "dataset.json"

    with open(dataset, "r") as file:
        data = json.load(file)

    validate_dataset(data)

    parcels = data["parcels"]
    capacity = data["vehicle_capacity"]
    warehouse = data["warehouse"]
    graph = build_graph(data["roads"])

    print("=" * 78)
    print("                      MINI-COURIER PLANNER")
    print("=" * 78)

    # Road network
    print("\n--- CITY ROAD NETWORK ---")

    for node, neighbours in graph.items():
        connections = ", ".join(
            f"{destination} ({distance} km)"
            for destination, distance in neighbours
        )
        print(f"{node:<12} -> {connections}")

    print(f"\nVehicle Capacity: {capacity} kg | Total Parcels: {len(parcels)}")

    # Incoming parcels
    print("\n--- INCOMING PARCELS ---")
    display_parcels(parcels)

    # Merge Sort
    print("\n--- STEP 1: PARCEL PRIORITIZATION (MERGE SORT) ---")

    sorted_parcels = merge_sort(parcels)
    display_parcels(sorted_parcels, ranked=True)

    # Knapsack
    print("\n--- STEP 2: OPTIMAL PACKAGE SELECTION (0/1 KNAPSACK) ---")

    selected, weight, priority = knapsack(
        sorted_parcels,
        capacity,
        show_table=True
    )

    selected_ids = {p["id"] for p in selected}

    deferred = [
        p["id"] for p in parcels
        if p["id"] not in selected_ids
    ]

    print("\nSelected Parcels:", ", ".join(p["id"] for p in selected))
    print("Deferred Parcels:", ", ".join(deferred) or "None")
    print(f"Vehicle Load: {weight}/{capacity} kg")
    print(f"Maximum Priority: {priority}")
    print(f"Vehicle Utilization: {weight / capacity * 100:.2f}%")

    # Dijkstra
    print("\n--- STEP 3: SHORTEST PATHS (DIJKSTRA) ---")

    distances, parents = dijkstra(graph, warehouse)

    print(f"{'Destination':<14}{'Distance':<12}Shortest Path")

    for node in sorted(distances):

        if node == warehouse:
            continue

        if distances[node] == float("inf"):
            print(f"{node:<14}{'INF':<12}Unreachable")
        else:
            path = reconstruct_path(parents, node)

            print(f"{node:<14}"
                  f"{str(distances[node]) + ' km':<12}"
                  f"{' -> '.join(path)}")

    # TSP
    print("\n--- STEP 4: DELIVERY ROUTE (NEAREST NEIGHBOUR TSP) ---")

    destinations = [p["destination"] for p in selected]

    route, total_distance, detailed_path = nearest_neighbour(
        graph,
        warehouse,
        destinations
    )

    print("Delivery Stops:", " -> ".join(route))
    print("Actual Path:", " -> ".join(detailed_path))
    print(f"Total Distance: {total_distance} km")

    # Visualization
    visualize_route(
        data["roads"],
        warehouse,
        selected,
        detailed_path,
        total_distance
    )

    # Final summary
    print("\n--- FINAL DELIVERY SUMMARY ---")

    print(f"{'Total Parcels':<24}: {len(parcels)}")
    print(f"{'Selected Parcels':<24}: {len(selected)}")
    print(f"{'Deferred Parcels':<24}: {len(deferred)}")
    print(f"{'Vehicle Load':<24}: {weight}/{capacity} kg")
    print(f"{'Vehicle Utilization':<24}: {weight / capacity * 100:.2f}%")
    print(f"{'Maximum Priority':<24}: {priority}")
    print(f"{'Total Travel Distance':<24}: {total_distance} km")

    print("=" * 78)
    print("             DELIVERY PLANNING COMPLETED SUCCESSFULLY")
    print("=" * 78)


if __name__ == "__main__":

    try:
        main()

    except (ValueError, KeyError, TypeError, OSError) as error:
        print(f"\nError: {error}")