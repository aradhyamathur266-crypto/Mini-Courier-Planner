def knapsack(parcels, capacity, show_table=False):

    n = len(parcels)

    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    # Build Dynamic Programming table
    for i in range(1, n + 1):

        weight = parcels[i - 1]["weight"]
        priority = parcels[i - 1]["priority"]

        for w in range(capacity + 1):

            if weight <= w:
                dp[i][w] = max(
                    dp[i - 1][w],
                    priority + dp[i - 1][w - weight]
                )
            else:
                dp[i][w] = dp[i - 1][w]

    # Display DP table
    if show_table:

        print("--- Knapsack DP Table (Parcel vs Capacity) ---")

        print(f"{'Parcel':<10} |", end="")

        for w in range(capacity + 1):
            print(f"{w:>3}", end="")

        print()
        print("-" * (12 + 3 * (capacity + 1)))

        for i in range(n + 1):

            label = "Empty" if i == 0 else parcels[i - 1]["id"]

            print(f"{label:<10} |", end="")

            for value in dp[i]:
                print(f"{value:>3}", end="")

            print()

    # Identify selected parcels
    selected = []
    remaining = capacity

    for i in range(n, 0, -1):

        if dp[i][remaining] != dp[i - 1][remaining]:

            parcel = parcels[i - 1]
            selected.append(parcel)
            remaining -= parcel["weight"]

    selected.reverse()

    total_weight = sum(p["weight"] for p in selected)
    total_priority = dp[n][capacity]

    return selected, total_weight, total_priority