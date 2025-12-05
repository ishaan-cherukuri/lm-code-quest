def in_bounds(i, j):
    return 0 <= i < 8 and 0 <= j < 8 
t = int(input())
#BLACK is lowercase 
#WHITE is uppercase
for i in range(t):
    grid = [list(token) for token in input()]
    for i in range(len(grid)):
        for j in range(len(grid)):
            if grid[i][j] == "k":
                black = (i, j)
            elif grid[i][j] == "K":
                 white = (i, j)

    for i in range(len(grid)):
        for j in range(len(grid)):
            if grid[i][j] == "p":
                if in_bounds(i - 1, j - 1):
                    if grid[i - 1][j - 1] == "." or grid[i - 1][j - 1] == "K":
                        grid[i - 1][j - 1] = "x"
                elif in_bounds(i - 1, j + 1)  or grid[i - 1][j - 1] == "K":
                    if grid[i - 1][j + 1] == ".":
                        grid[i - 1][j + 1] = "x"
            elif grid[i][j] == ""