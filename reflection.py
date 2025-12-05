t = int(input())

for i in range(t):
    n = int(input())
    grid = [input() for i in range(n)]
    method = input()

    if method == "X":
        for token in grid[::-1]:
            print(token)
    if method == "Y":
        for token in grid:
            print(token[::-1])

    else:
        res = {}
        for h in range(n):
            for w in range(len(grid[h])):
                res[(w, h)] = grid[h][w]
        print(res)

