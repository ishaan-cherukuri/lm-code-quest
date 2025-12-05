# https://lmcodequestacademy.com/api/static/problems/goofy-gorillas

n = int(input())

results = []
for i in range(n):
    x, y = [token for token in input().split()]

    if x == y:
        results.append("true")
    else:
        results.append("false")

for result in results:
    print(result)
