#https://lmcodequestacademy.com/api/static/problems/brick-house

def is_long_enough(bricks):
    small = bricks[0]
    big = bricks[1]
    target = bricks[2]
    
    for i in range(big + 1):
        for j in range(small + 1):
            if ((i * 5) + j) == target:
                return "true"
            
    return "false"
            
n = int(input())

result = []
for i in range(n):
    bricks = [int(token) for token in input().split()]
    result.append(is_long_enough(bricks))
    
for res in result:
    print(res)