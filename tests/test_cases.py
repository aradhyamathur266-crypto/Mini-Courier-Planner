from algorithms.sorting import merge_sort
from algorithms.knapsack import knapsack
from algorithms.dijkstra import build_graph, dijkstra
from algorithms.tsp import nearest_neighbour
from utils.validation import validate_dataset

def run_tests():

    parcels = [
        {"id": "P1", "weight": 4, "priority": 8,
         "deadline": 2, "destination": "A"},

        {"id": "P2", "weight": 6, "priority": 10,
         "deadline": 1, "destination": "B"},

        {"id": "P3", "weight": 3, "priority": 5,
         "deadline": 2, "destination": "C"}
    ]

    print("=" * 55)
    print("MINI-COURIER PLANNER - ADVANCED TEST CASES")
    print("=" * 55)

    # Test 1: Empty parcel list
    assert merge_sort([]) == []
    print("Test 1: Empty parcel list - PASSED")

    # Test 2: Equal deadlines
    ordered = merge_sort(parcels)
    assert [p["id"] for p in ordered] == ["P2", "P1", "P3"]
    print("Test 2: Deadline and priority sorting - PASSED")

    # Test 3: Zero packing capacity
    selected, weight, priority = knapsack(parcels, 0)
    assert selected == [] and weight == 0 and priority == 0
    print("Test 3: Zero packing capacity - PASSED")

    # Test 4: All parcels fit
    selected, weight, priority = knapsack(parcels, 20)
    assert len(selected) == 3 and priority == 23
    print("Test 4: Sufficient vehicle capacity - PASSED")

    # Test 5: Insufficient capacity
    selected, weight, priority = knapsack(parcels, 2)
    assert selected == []
    print("Test 5: Insufficient vehicle capacity - PASSED")

    # Test 6: Disconnected graph
    graph = build_graph([
        ["Warehouse", "A", 4],
        ["B", "C", 3]
    ])

    distances, _ = dijkstra(graph, "Warehouse")
    assert distances["B"] == float("inf")
    print("Test 6: Unreachable destination - PASSED")

    # Test 7: Single delivery location
    graph = build_graph([
        ["Warehouse", "A", 4]
    ])

    route, distance, _ = nearest_neighbour(
        graph, "Warehouse", ["A"]
    )

    assert distance == 8
    assert route == ["Warehouse", "A", "Warehouse"]
    print("Test 7: Single delivery route - PASSED")

    # Test 8: No selected destinations
    route, distance, _ = nearest_neighbour(
        graph, "Warehouse", []
    )

    assert distance == 0
    print("Test 8: Empty delivery route - PASSED")

    # Test 9: Invalid road distance
    invalid_data = {
        "vehicle_capacity": 15,
        "warehouse": "Warehouse",
        "parcels": parcels,
        "roads": [["Warehouse", "A", -4]]
    }

    try:
        validate_dataset(invalid_data)
    except ValueError:
        print("Test 9: Negative road distance - PASSED")
    else:
        raise AssertionError("Validation failed")

    # Test 10: Duplicate delivery destinations
    route, distance, _ = nearest_neighbour(
        graph, "Warehouse", ["A", "A"]
    )

    assert distance == 8
    print("Test 10: Duplicate destinations - PASSED")

    print("=" * 55)
    print("All 10 advanced test cases passed successfully!")
    print("=" * 55)


if __name__ == "__main__":
    run_tests()