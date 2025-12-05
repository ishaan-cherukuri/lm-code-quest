# https://lmcodequestacademy.com/api/static/problems/helicopter-rescue
def sort_(dicts):
    return sorted(
        dicts, key=lambda x: (int(x["height"]), int(x["y val"]), int(x["x val"]))
    )


t = int(input())

points = [(-1, 0), (0, 1), (1, 0), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1)]

for i in range(t):
    n, m = [int(token) for token in input().split()]

    results = []
    grid = []
    for i in range(n):
        grid.append([token for token in input().split()])
    for h in range(n):
        for w in range(m):
            spot = grid[h][w]
            if spot[-1] == "W":
                continue
            else:
                locks = 1
            for dx, dy in points:
                x, y = h + dx, w + dy
                if 0 <= x < n and 0 <= y < m:
                    # if printing directions print dx, dy
                    # if printing positions in the grid 2d array print x y
                    if spot and grid[x][y] and int(spot[:-1:]) > int(grid[x][y][:-1:]):
                        locks = 0
            if locks == 1:
                results.append({"height": spot[:-1:], "y val": h, "x val": w})
    sorted_results = sort_(results)

    for result in sorted_results:
        print(
            result["height"] + " " + str(result["y val"]) + " " + str(result["x val"])
        )
