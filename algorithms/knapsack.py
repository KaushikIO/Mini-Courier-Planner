"""0/1 Knapsack dynamic programming for vehicle parcel selection."""


def knapsack(parcels, capacity):
    """Maximize total parcel value within integer capacity; return chosen parcels and DP value."""
    if capacity < 0:
        raise ValueError("Vehicle capacity cannot be negative")
    if any(int(p["weight"]) <= 0 for p in parcels):
        raise ValueError("Parcel weights must be positive integers")
    n = len(parcels)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i, parcel in enumerate(parcels, 1):
        w, value = int(parcel["weight"]), int(parcel["value"])
        for c in range(capacity + 1):
            dp[i][c] = dp[i - 1][c]
            if w <= c:
                dp[i][c] = max(dp[i][c], value + dp[i - 1][c - w])
    chosen, c = [], capacity
    for i in range(n, 0, -1):
        if dp[i][c] != dp[i - 1][c]:
            chosen.append(parcels[i - 1])
            c -= int(parcels[i - 1]["weight"])
    chosen.reverse()
    return {"selected": chosen, "total_weight": sum(int(p["weight"]) for p in chosen),
            "total_value": dp[n][capacity], "capacity": capacity, "dp_table": dp}
