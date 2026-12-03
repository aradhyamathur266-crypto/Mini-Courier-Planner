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

    passed = 0
    total = 10

    print("=" * 65)
    print("                  MINI-COURIER PLANNER")
    print("                   ADVANCED TEST REPORT")
    print("=" * 65)

    print("\n--- Sorting and Package Selection ---")

    # Test 1: Empty parcel list
    assert merge_sort([]) == []
    print("[PASS] Test 01: Empty parcel list")
    passed += 1

    # Test 2: Equal deadlines
    ordered = merge_sort(parcels)

    assert [p["id"] for p in ordered] == [
        "P2", "P1", "P3"
    ]

    print("[PASS] Test 02: Deadline and priority ordering")
    passed += 1

    # Test 3: Zero packing capacity
    selected, weight, priority = knapsack(parcels, 0)

    assert selected == [] and weight == 0 and priority == 0

    print("[PASS] Test 03: Zero vehicle capacity")
    passed += 1

    # Test 4: All parcels fit
    selected, weight, priority = knapsack(parcels, 20)

    assert len(selected) == 3
    assert weight == 13 and priority == 23

    print("[PASS] Test 04: Sufficient vehicle capacity")
    passed += 1

    # Test 5: Insufficient capacity
    selected, weight, priority = knapsack(parcels, 2)

    assert selected == [] and weight == 0 and priority == 0

    print("[PASS] Test 05: Insufficient vehicle capacity")
    passed += 1

    print("\n--- Graph and Route Optimization ---")

    # Test 6: Disconnected graph
    graph = build_graph([
        ["Warehouse", "A", 4],
        ["B", "C", 3]
    ])

    distances, _ = dijkstra(graph, "Warehouse")

    assert distances["B"] == float("inf")

    print("[PASS] Test 06: Unreachable destination")
    passed += 1

    # Test 7: Single delivery location
    graph = build_graph([
        ["Warehouse", "A", 4]
    ])

    route, distance, _ = nearest_neighbour(
        graph, "Warehouse", ["A"]
    )

    assert distance == 8
    assert route == ["Warehouse", "A", "Warehouse"]

    print("[PASS] Test 07: Single destination route")
    passed += 1

    # Test 8: No selected destinations
    route, distance, _ = nearest_neighbour(
        graph, "Warehouse", []
    )

    assert distance == 0

    print("[PASS] Test 08: Empty delivery route")
    passed += 1

    # Test 9: Duplicate delivery destinations
    route, distance, _ = nearest_neighbour(
        graph, "Warehouse", ["A", "A"]
    )

    assert distance == 8
    assert route == ["Warehouse", "A", "Warehouse"]

    print("[PASS] Test 09: Duplicate delivery destinations")
    passed += 1

    print("\n--- Input Validation ---")

    # Test 10: Invalid road distance
    invalid_data = {
        "vehicle_capacity": 15,
        "warehouse": "Warehouse",
        "parcels": parcels,
        "roads": [
            ["Warehouse", "A", -4],
            ["A", "B", 3],
            ["B", "C", 5]
        ]
    }

    try:
        validate_dataset(invalid_data)

    except ValueError:
        print("[PASS] Test 10: Negative road distance")
        passed += 1

    else:
        raise AssertionError("Validation failed")

    # Final test summary
    failed = total - passed
    success_rate = (passed / total) * 100

    print("\n--- Test Summary ---")
    print(f"Total Tests  : {total}")
    print(f"Passed       : {passed}")
    print(f"Failed       : {failed}")
    print(f"Success Rate : {success_rate:.0f}%")

    print("=" * 65)
    print("             ALL TESTS PASSED SUCCESSFULLY")
    print("=" * 65)


if __name__ == "__main__":
    run_tests()