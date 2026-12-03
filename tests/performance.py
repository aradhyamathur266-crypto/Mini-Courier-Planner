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


# Measure median execution time in milliseconds
def measure(function, *args):

    timings = []

    for _ in range(5):
        start = time.perf_counter()
        function(*args)
        end = time.perf_counter()

        timings.append((end - start) * 1000)

    return median(timings)


# Basic correctness tests
def correctness_tests():

    parcels = [
        {"id": "P1", "weight": 2, "priority": 3,
         "deadline": 2, "destination": "A"},

        {"id": "P2", "weight": 3, "priority": 5,
         "deadline": 1, "destination": "B"},

        {"id": "P3", "weight": 4, "priority": 6,
         "deadline": 3, "destination": "C"}
    ]

    ordered = merge_sort(parcels)

    assert [p["id"] for p in ordered] == [
        "P2", "P1", "P3"
    ]

    selected, weight, priority = knapsack(parcels, 5)

    assert weight == 5
    assert priority == 8

    graph = build_graph([
        ["Warehouse", "A", 2],
        ["A", "B", 3],
        ["Warehouse", "B", 10]
    ])

    distances, _ = dijkstra(graph, "Warehouse")

    assert distances["B"] == 5

    route, distance, path = nearest_neighbour(
        graph, "Warehouse", ["A", "B"]
    )

    assert route == ["Warehouse", "A", "B", "Warehouse"]
    assert distance == 10

    print("All four correctness tests PASSED!")


def performance_test():

    sizes = [10, 25, 50, 100, 200]

    results = {
        "Merge Sort": [],
        "Knapsack": [],
        "Dijkstra": [],
        "Nearest Neighbour TSP": []
    }

    print("\nMINI-COURIER PLANNER")
    print("PERFORMANCE ANALYSIS")
    print("=" * 75)

    correctness_tests()

    print("\nExecution times in milliseconds")
    print("-" * 75)

    print(f"{'Size':<10}{'Merge Sort':<15}"
          f"{'Knapsack':<15}{'Dijkstra':<15}{'TSP':<15}")

    for n in sizes:

        parcels, graph, capacity = generate_dataset(n)

        ordered = merge_sort(parcels)

        selected, weight, priority = knapsack(
            ordered, capacity
        )

        destinations = [
            p["destination"] for p in selected
        ]

        sort_time = measure(merge_sort, parcels)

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

        print(f"{n:<10}{sort_time:<15.4f}"
              f"{knapsack_time:<15.4f}"
              f"{dijkstra_time:<15.4f}"
              f"{tsp_time:<15.4f}")

    # Save runtime results as CSV
    with open(
        RESULTS / "runtime_results.csv",
        "w",
        newline=""
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            "Dataset Size",
            *results.keys()
        ])

        for i, n in enumerate(sizes):
            writer.writerow([
                n,
                *[values[i] for values in results.values()]
            ])

    # Combined runtime comparison chart
    plt.figure(figsize=(10, 6))

    for algorithm, values in results.items():
        plt.plot(
            sizes,
            values,
            marker="o",
            linewidth=2,
            label=algorithm
        )

    plt.title("Mini-Courier Planner: Runtime Comparison")
    plt.xlabel("Number of Parcels")
    plt.ylabel("Execution Time (ms)")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.tight_layout()

    plt.savefig(
        RESULTS / "runtime_comparison.png",
        dpi=300
    )

    plt.close()

    # Individual algorithm performance charts
    fig, axes = plt.subplots(2, 2, figsize=(12, 8))

    for ax, (algorithm, values) in zip(
        axes.flat, results.items()
    ):

        ax.plot(sizes, values, marker="o")
        ax.set_title(algorithm)
        ax.set_xlabel("Dataset Size")
        ax.set_ylabel("Runtime (ms)")
        ax.grid(alpha=0.3)

    fig.suptitle("Individual Algorithm Performance")
    plt.tight_layout()

    plt.savefig(
        RESULTS / "individual_performance.png",
        dpi=300
    )

    plt.close()

    print("\nPerformance testing completed successfully!")
    print("Runtime data and charts saved in results folder.")


if __name__ == "__main__":
    performance_test()