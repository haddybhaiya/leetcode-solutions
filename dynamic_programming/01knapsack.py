def solve_tab(max_cap, weights, values):
    grid = [[0] * (max_cap + 1) for _ in range(len(weights) + 1)]
    for item in range(1, len(weights) + 1):
        for cap in range(1, max_cap + 1):
            skip = grid[item - 1][cap]
            take = values[item - 1] + grid[item - 1][cap - weights[item - 1]] if weights[item - 1] <= cap else 0
            grid[item][cap] = max(take, skip)
    return grid[-1][-1]
