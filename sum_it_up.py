#https://lmcodequestacademy.com/api/static/problems/sum-it-up

n = int(input())

results = []
for i in range(n):
    n1, n2 = [int(token) for token in input().split()]

    if n1 == n2:
        results.append((n1 + n2) * 2)
        
    else:
        results.append(n1 + n2)

for result in results:
    print(result)