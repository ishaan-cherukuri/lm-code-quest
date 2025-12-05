# https://lmcodequestacademy.com/api/static/problems/positive-negative

n = int(input())

results = []
for i in range(n):
    num = int(input())
    if num > 0:
        results.append("POSITIVE")
    else:
        results.append("NEGATIVE")

for result in results:
    print(result)
