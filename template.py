# https://lmcodequestacademy.com/api/static/problems/{problem}

# function which solves the problem
def solve(bricks):
    small = bricks[0]
    big = bricks[1]
    target = bricks[2]
    
    for i in range(big + 1):
        for j in range(small + 1):
            if ((i * 5) + j) == target:
                return "true"
            
    return "false"

# test cases
n = int(input())

results = []

for i in range(n):
    # process inputs each test case

    # solve the problem
    result = solve()
    
    results.append(result)

for result in results:
    print(result)