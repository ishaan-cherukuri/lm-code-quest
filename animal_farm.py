# https://lmcodequestacademy.com/api/static/problems/animal-farm

n = int(input())

result = []
for i in range(n):
    animals = [int(token) for token in input().split()]
    result.append((animals[0] * 2) + (animals[1] * 4) + (animals[2] * 4))

for res in result:
    print(res)
