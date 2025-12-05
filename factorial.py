# https://lmcodequestacademy.com/api/static/problems/factorial

def factorial(n):
    if n == 0:
        return 1
    
    result = 1
    for i in range(2, n + 1):
        result *= i
    
    return result

n = int(input())

result = [factorial(int(input())) for i in range(n)]

for res in result:
    print(res)