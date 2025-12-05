t = int(input())

points = [(0, 1), (0, -1), (1, 0), (-1, 0), (1, -1), (1, 1), (-1, 1), (-1, -1)]

for i in range(t):
    m, n = [int(token) for token in input().split()]
    grid = []
    for i in range(m):
        x = [token for token in input().split()]
        grid.append(x)

    for w in range(m):
        for h in range(n):
            spot = grid[w][h]

            elev = int(spot[:-1])
            ter = spot[-1]
            cor_points = []
            print(elev, ter, h, w)
            for point in points:
                x, y = point
                print(x + h, y - w)
                if 0 <= x + h <= n - 1 and 0 <= y - w <= m - 1:
                    cor_points.append(point)

            print(cor_points)
            print()
