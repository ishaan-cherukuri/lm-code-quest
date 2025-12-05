# https://lmcodequestacademy.com/api/static/problems/finding-nimo

n = int(input())

results = []
for i in range(n):
    words = [token for token in input().split()]
    results.append(words.index("Nimo") + 1)

for result in results:
    print(result)
