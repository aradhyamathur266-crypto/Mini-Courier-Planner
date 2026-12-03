import random
import time
import csv
from pathlib import Path
from statistics import median

import matplotlib.pyplot as plt

from algorithms.sorting import merge_sort
from algorithms.knapsack import knapsack
from algorithms.dijkstra import build_graph, dijkstra
from algorithms.tsp import nearest_neighbour

random.seed(42)

RESULTS = Path(__file__).resolve().parent.parent / "results"
RESULTS.mkdir(exist_ok=True)


# Generate sample datasets
def generate_dataset(n):

    parcels = []
    roads = []

    locations = ["Warehouse"] + [
        f"L{i}" for i in range(1, n + 1)
    ]

    for i in range(n):
        parcels.append({
            "id": f"P{i + 1}",
            "destination": locations[i + 1],
            "weight": random.randint(1, 10),
            "priority": random.randint(1, 10),
            "deadline": random.randint(1, 24)
        })

    # Create a connected road network
    for i in range(n):
        roads.append([
            locations[i],
            locations[i + 1],
            random.randint(1, 20)
        ])

    # Add additional roads
    for _ in range(n * 2):
        u, v = random.sample(locations, 2)
        roads.append([u, v, random.randint(1, 20)])

    capacity = n * 3

    return parcels, build_graph(roads), capacity


# Measure median execution time
def measure(function, *args):

    timings = []

    for _ in range(5):
        start = time.perf_counter()
        function(*args)
        end = time.perf_counter()

        timings.append((end - start) * 1000)

    return median(timings)


# Algorithm correctness verification
def correctness_tests():

    print("\n--- Algorithm Correctness Verification ---")

    parcels = [
        {"id": "P1", "weight": 2, "priority": 3,
         "deadline": 2, "destination": "A"},

        {"id": "P2", "weight": 3, "priority": 5,
         "deadline": 1, "destination": "B"},

        {"id": "P3", "weight": 4, "priority": 6,
         "deadline": 3, "destination": "C"}
    ]

    # Merge Sort
    ordered = merge_sort(parcels)

    assert [p["id"] for p in ordered] == [
        "P2", "P1", "P3"
    ]

    print("[PASS] Merge Sort - Correct parcel prioritization")

    # Knapsack
    selected, weight, priority = knapsack(parcels, 5)

    assert weight == 5
    assert priority == 8

    print("[PASS] 0/1 Knapsack - Optimal package selection")

    # Dijkstra
    graph = build_graph([
        ["Warehouse", "A", 2],
        ["A", "B", 3],
        ["Warehouse", "B", 10]
    ])

    distances, _ = dijkstra(graph, "Warehouse")

    assert distances["B"] == 5

    print("[PASS] Dijkstra - Correct shortest distance")

    # TSP
    route, distance, path = nearest_neighbour(
        graph, "Warehouse", ["A", "B"]
    )

    assert route == ["Warehouse", "A", "B", "Warehouse"]
    assert distance == 10

    print("[PASS] Nearest Neighbour TSP - Valid delivery route")

    print("Result: 4/4 correctness tests passed.")


def performance_test():

    datasets = {
        "Small": 10,
        "Medium": 50,
        "Large": 100,
        "Extra Large": 200
    }

    labels = list(datasets.keys())
    sizes = list(datasets.values())

    results = {
        "Merge Sort": [],
        "Knapsack": [],
        "Dijkstra": [],
        "Nearest Neighbour TSP": []
    }

    print("=" * 78)
    print("                       MINI-COURIER PLANNER")
    print("                   ALGORITHM PERFORMANCE ANALYSIS")
    print("=" * 78)

    print("Benchmark Method: Median of 5 executions")
    print("Runtime Unit: Milliseconds (ms)")

    correctness_tests()

    # Dataset information
    print("\n--- Dataset Configuration ---")

    for category, n in datasets.items():
        print(
            f"{category:<12}: {n:>3} parcels | "
            f"{n + 1:>3} locations | "
            f"Capacity: {n * 3} kg"
        )

    # Runtime comparison
    print("\n--- Algorithm Runtime Comparison (ms) ---")

    print("-" * 78)

    print(
        f"{'Dataset':<15}"
        f"{'Merge Sort':<15}"
        f"{'Knapsack':<15}"
        f"{'Dijkstra':<15}"
        f"{'TSP':<15}"
    )

    print("-" * 78)

    for category, n in datasets.items():

        parcels, graph, capacity = generate_dataset(n)

        ordered = merge_sort(parcels)

        selected, weight, priority = knapsack(
            ordered, capacity
        )

        destinations = [
            p["destination"] for p in selected
        ]

        sort_time = measure(
            merge_sort, parcels
        )

        knapsack_time = measure(
            knapsack, ordered, capacity
        )

        dijkstra_time = measure(
            dijkstra, graph, "Warehouse"
        )

        tsp_time = measure(
            nearest_neighbour,
            graph,
            "Warehouse",
            destinations
        )

        results["Merge Sort"].append(sort_time)
        results["Knapsack"].append(knapsack_time)
        results["Dijkstra"].append(dijkstra_time)
        results["Nearest Neighbour TSP"].append(tsp_time)

        print(
            f"{category:<15}"
            f"{sort_time:<15.4f}"
            f"{knapsack_time:<15.4f}"
            f"{dijkstra_time:<15.4f}"
            f"{tsp_time:<15.4f}"
        )

    print("-" * 78)

    # Save runtime results as CSV
    with open(
        RESULTS / "runtime_results.csv",
        "w",
        newline=""
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            "Dataset Category",
            "Number of Parcels",
            "Vehicle Capacity (kg)",
            *results.keys()
        ])

        for i, (category, n) in enumerate(datasets.items()):

            writer.writerow([
                category,
                n,
                n * 3,
                *[
                    round(values[i], 6)
                    for values in results.values()
                ]
            ])

    # Combined runtime comparison chart
    plt.figure(figsize=(10, 6))

    for algorithm, values in results.items():

        plt.plot(
            sizes,
            values,
            marker="o",
            linewidth=2,
            markersize=7,
            label=algorithm
        )

    plt.title(
        "Mini-Courier Planner: Runtime Comparison",
        fontsize=14,
        fontweight="bold"
    )

    plt.xlabel("Dataset Size")
    plt.ylabel("Execution Time (ms)")
    plt.xticks(sizes, labels)

    plt.legend()
    plt.grid(alpha=0.3)
    plt.tight_layout()

    plt.savefig(
        RESULTS / "runtime_comparison.png",
        dpi=300
    )

    plt.close()

    # Individual algorithm performance charts
    fig, axes = plt.subplots(
        2, 2, figsize=(12, 8)
    )

    for ax, (algorithm, values) in zip(
        axes.flat, results.items()
    ):

        ax.plot(
            sizes,
            values,
            marker="o",
            linewidth=2,
            markersize=6
        )

        ax.set_title(
            algorithm,
            fontweight="bold"
        )

        ax.set_xlabel("Dataset Size")
        ax.set_ylabel("Runtime (ms)")
        ax.set_xticks(sizes)
        ax.set_xticklabels(labels, fontsize=9)
        ax.grid(alpha=0.3)

    fig.suptitle(
        "Individual Algorithm Performance",
        fontsize=16,
        fontweight="bold"
    )

    plt.tight_layout(rect=[0, 0, 1, 0.95])

    plt.savefig(
        RESULTS / "individual_performance.png",
        dpi=300
    )

    plt.close()

    # Final summary
    print("\n--- Generated Results ---")
    print("[SAVED] runtime_results.csv")
    print("[SAVED] runtime_comparison.png")
    print("[SAVED] individual_performance.png")

    print("=" * 78)
    print("                 PERFORMANCE TESTING COMPLETED")
    print("=" * 78)


if __name__ == "__main__":
    performance_test()